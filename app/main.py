import logging
from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, ConfigDict, Field
from starlette.responses import JSONResponse
from starlette.types import ASGIApp, Receive, Scope, Send

from .engine import predict, MODEL

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("churn-api")
MAX_REQUEST_BODY_BYTES = 16 * 1024

app = FastAPI(
    title="Customer Churn Prediction API",
    version=MODEL["version"],
    description=(
        "Educational churn prediction API using the public UCI Iranian Churn dataset."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")


@app.exception_handler(RequestValidationError)
async def validation_error_handler(request, exc: RequestValidationError):
    logger.info("Input validation rejected request; path=%s", request.url.path)
    return JSONResponse(
        status_code=422,
        content={
            "detail": [
                {
                    "loc": list(error["loc"]),
                    "msg": error["msg"],
                    "type": error["type"],
                }
                for error in exc.errors()
            ]
        },
    )


class PredictionInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    call_failure_count: int = Field(strict=True, ge=0, le=36)
    complaints: int = Field(strict=True, ge=0, le=1)
    subscription_length_months: int = Field(strict=True, ge=3, le=47)
    charge_amount_band: int = Field(strict=True, ge=0, le=10)
    seconds_of_use: int = Field(strict=True, ge=0, le=17090)
    frequency_of_use: int = Field(strict=True, ge=0, le=255)
    frequency_of_sms: int = Field(strict=True, ge=0, le=522)
    distinct_called_numbers: int = Field(strict=True, ge=0, le=97)
    age_group: int = Field(strict=True, ge=1, le=5)
    tariff_plan: int = Field(strict=True, ge=1, le=2)
    customer_value: float = Field(
        strict=True, ge=0, le=2165.28, allow_inf_nan=False
    )

@app.get("/health")
def health():
    return {"status": "ok", "model_version": MODEL["version"]}

@app.get("/ready")
def ready():
    return {"status": "ready", "model_version": MODEL["version"]}

@app.post("/predict")
def prediction(body: PredictionInput):
    try:
        result = predict(body.model_dump())
        logger.info("Prediction completed successfully; model=%s", MODEL["version"])
        return result
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


class RequestBodyTooLarge(Exception):
    pass


class RequestBodyLimitMiddleware:
    def __init__(self, app: ASGIApp, max_body_bytes: int):
        self.app = app
        self.max_body_bytes = max_body_bytes

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        content_length = next(
            (value for name, value in scope["headers"] if name.lower() == b"content-length"),
            None,
        )
        if content_length is not None:
            try:
                if int(content_length) > self.max_body_bytes:
                    response = JSONResponse(
                        {"detail": "Request body too large"}, status_code=413
                    )
                    await response(scope, receive, send)
                    return
            except ValueError:
                pass

        received_bytes = 0

        async def limited_receive():
            nonlocal received_bytes
            message = await receive()
            if message["type"] == "http.request":
                received_bytes += len(message.get("body", b""))
                if received_bytes > self.max_body_bytes:
                    raise RequestBodyTooLarge
            return message

        response_started = False

        async def tracked_send(message):
            nonlocal response_started
            if message["type"] == "http.response.start":
                response_started = True
            await send(message)

        try:
            await self.app(scope, limited_receive, tracked_send)
        except RequestBodyTooLarge:
            if response_started:
                raise
            response = JSONResponse(
                {"detail": "Request body too large"}, status_code=413
            )
            await response(scope, receive, send)


app = RequestBodyLimitMiddleware(app, MAX_REQUEST_BODY_BYTES)
