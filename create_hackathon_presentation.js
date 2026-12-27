const pptxgen = require("pptxgenjs");

const pptx = new pptxgen();
pptx.layout = "LAYOUT_WIDE";
pptx.author = "LegacyHub Team";
pptx.subject = "ACM CODENITE 2027 Idea Submission";
pptx.title = "LegacyHub";
pptx.company = "[Enter College Name]";
pptx.lang = "en-US";
pptx.theme = {
  headFontFace: "Aptos Display",
  bodyFontFace: "Aptos",
  lang: "en-US",
};

const C = {
  navy: "12233F",
  blue: "2458A6",
  teal: "19A7A0",
  cyan: "DDF4F2",
  orange: "F59E0B",
  paleOrange: "FFF2D6",
  white: "FFFFFF",
  ink: "172033",
  gray: "64748B",
  light: "F4F7FB",
  red: "DC2626",
  green: "16A34A",
};

function addBackground(slide, dark = false) {
  slide.background = { color: dark ? C.navy : C.white };
}

function addHeader(slide, section, title, slideNo) {
  slide.addText(section.toUpperCase(), {
    x: 0.6, y: 0.28, w: 3.5, h: 0.25,
    fontFace: "Aptos", fontSize: 10, bold: true, color: C.teal,
    charSpacing: 1.2, margin: 0,
  });
  slide.addText(title, {
    x: 0.6, y: 0.55, w: 11.4, h: 0.55,
    fontFace: "Aptos Display", fontSize: 28, bold: true, color: C.navy,
    margin: 0,
  });
  slide.addShape(pptx.ShapeType.line, {
    x: 0.6, y: 1.18, w: 12.1, h: 0,
    line: { color: "DDE5EF", width: 1 },
  });
  slide.addText(String(slideNo).padStart(2, "0"), {
    x: 12.2, y: 7.05, w: 0.5, h: 0.18,
    fontSize: 9, color: C.gray, align: "right", margin: 0,
  });
  slide.addText("ACM CODENITE 2027  |  LegacyHub", {
    x: 0.6, y: 7.05, w: 4.2, h: 0.18,
    fontSize: 8, color: C.gray, margin: 0,
  });
}

function addCard(slide, x, y, w, h, title, body, accent = C.teal, options = {}) {
  slide.addShape(pptx.ShapeType.roundRect, {
    x, y, w, h,
    rectRadius: 0.08,
    fill: { color: options.fill || C.white },
    line: { color: "DDE5EF", width: 1 },
  });
  slide.addShape(pptx.ShapeType.rect, {
    x, y, w: 0.08, h,
    fill: { color: accent },
    line: { color: accent, transparency: 100 },
  });
  slide.addText(title, {
    x: x + 0.28, y: y + 0.22, w: w - 0.5, h: 0.32,
    fontSize: 15, bold: true, color: C.navy, margin: 0,
  });
  slide.addText(body, {
    x: x + 0.28, y: y + 0.64, w: w - 0.5, h: h - 0.82,
    fontSize: options.fontSize || 12, color: C.ink,
    breakLine: false, valign: "top", margin: 0,
    bullet: options.bullet,
  });
}

// Slide 1
{
  const slide = pptx.addSlide();
  addBackground(slide, true);
  slide.addShape(pptx.ShapeType.rect, {
    x: 0, y: 0, w: 13.333, h: 7.5,
    fill: { color: C.navy },
    line: { transparency: 100 },
  });
  slide.addShape(pptx.ShapeType.ellipse, {
    x: 9.2, y: -1.3, w: 5.2, h: 5.2,
    fill: { color: C.teal, transparency: 55 },
    line: { transparency: 100 },
  });
  slide.addShape(pptx.ShapeType.ellipse, {
    x: 10.5, y: 5.1, w: 3.8, h: 3.8,
    fill: { color: C.orange, transparency: 72 },
    line: { transparency: 100 },
  });
  slide.addText("ACM CODENITE 2027", {
    x: 0.75, y: 0.55, w: 4.5, h: 0.3,
    fontSize: 12, bold: true, color: C.teal, charSpacing: 1.5, margin: 0,
  });
  slide.addText("LEGACYHUB", {
    x: 0.75, y: 1.65, w: 7.6, h: 0.85,
    fontFace: "Aptos Display", fontSize: 44, bold: true, color: C.white, margin: 0,
  });
  slide.addText("Campus Knowledge Continuity Platform", {
    x: 0.78, y: 2.55, w: 7.2, h: 0.5,
    fontSize: 21, color: "C7D5EB", margin: 0,
  });
  slide.addText("What seniors learned becomes the next team’s starting point.", {
    x: 0.78, y: 3.25, w: 7.4, h: 0.7,
    fontSize: 18, italic: true, color: C.white, margin: 0,
  });
  slide.addShape(pptx.ShapeType.roundRect, {
    x: 0.75, y: 5.35, w: 7.9, h: 1.25,
    rectRadius: 0.08,
    fill: { color: "1B3154", transparency: 12 },
    line: { color: "355178", width: 1 },
  });
  slide.addText([
    { text: "Problem Statement ID  ", options: { bold: true, color: C.teal } },
    { text: "[Enter ID / N/A]\n", options: { color: C.white } },
    { text: "Problem Statement  ", options: { bold: true, color: C.teal } },
    { text: "Knowledge loss in college clubs and project teams\n", options: { color: C.white } },
    { text: "Theme  ", options: { bold: true, color: C.teal } },
    { text: "[Enter Theme / N/A]     ", options: { color: C.white } },
    { text: "Category  ", options: { bold: true, color: C.teal } },
    { text: "Software", options: { color: C.white } },
  ], {
    x: 1.05, y: 5.58, w: 7.3, h: 0.82,
    fontSize: 11, margin: 0, breakLine: false,
  });
  slide.addText("Team ID  [Enter Team ID]\nTeam Name  [Enter Team Name]\nTeam Members  Aryan + [Add names]\nCollege / Institution  [Enter College Name]", {
    x: 9.05, y: 5.15, w: 3.45, h: 1.55,
    fontSize: 11, color: C.white, margin: 0.12,
    fill: { color: C.teal, transparency: 78 },
    line: { color: C.teal, width: 1 },
  });
  slide.addText("[Team Name]", {
    x: 0.75, y: 7.05, w: 2.5, h: 0.2,
    fontSize: 9, color: "9FB2CC", margin: 0,
  });
  slide.addText("1", {
    x: 12.1, y: 7.05, w: 0.5, h: 0.18,
    fontSize: 9, color: "9FB2CC", align: "right", margin: 0,
  });
}

// Slide 2
{
  const slide = pptx.addSlide();
  addBackground(slide);
  addHeader(slide, "01  Idea", "A persistent memory system for every college team", 2);

  addCard(slide, 0.6, 1.48, 3.7, 4.9, "PROBLEM",
    "Knowledge is scattered across WhatsApp, personal drives, emails and alumni contacts.\n\nWhen seniors graduate:\n• Decisions lose their context\n• Mistakes get repeated\n• Handover takes too long\n• Useful projects become abandoned", C.orange);

  addCard(slide, 4.82, 1.48, 3.7, 4.9, "PROPOSED SOLUTION",
    "LegacyHub centralizes knowledge for every club and project.\n\n• Capture decisions, failures and lessons\n• Organize documents by project and topic\n• Ask AI questions with cited sources\n• Generate an automated handover\n• Verify and review old knowledge", C.teal);

  addCard(slide, 9.04, 1.48, 3.7, 4.9, "INNOVATION",
    "Not just storage or a chatbot.\n\n✓ Decision memory — why choices were made\n✓ Failure memory — what went wrong\n✓ Verified RAG — answer + source\n✓ Automatic handover — next steps ready\n✓ Knowledge health — expiry and review alerts", C.blue);

  slide.addText("CAPTURE  →  VERIFY  →  ORGANIZE  →  ASK  →  CONTINUE", {
    x: 1.2, y: 6.65, w: 10.9, h: 0.35,
    fontSize: 15, bold: true, color: C.navy, align: "center", margin: 0,
  });
}

// Slide 3
{
  const slide = pptx.addSlide();
  addBackground(slide);
  addHeader(slide, "02  Technical Approach", "Built as a RAG-powered knowledge platform", 3);

  const labels = [
    ["Frontend", "React / Next.js", C.blue],
    ["Backend", "FastAPI / Node.js", C.teal],
    ["Database", "PostgreSQL + pgvector", C.orange],
    ["AI / ML", "Embeddings + LLM RAG", C.blue],
  ];
  labels.forEach((item, i) => {
    const x = 0.6 + i * 3.03;
    slide.addShape(pptx.ShapeType.roundRect, {
      x, y: 1.45, w: 2.75, h: 0.92,
      rectRadius: 0.06,
      fill: { color: C.light },
      line: { color: "DDE5EF", width: 1 },
    });
    slide.addText(item[0], {
      x: x + 0.16, y: 1.58, w: 1.1, h: 0.22,
      fontSize: 10, bold: true, color: item[2], margin: 0,
    });
    slide.addText(item[1], {
      x: x + 0.16, y: 1.91, w: 2.43, h: 0.26,
      fontSize: 12, bold: true, color: C.navy, margin: 0,
    });
  });

  slide.addText("IMPLEMENTATION FLOW", {
    x: 0.6, y: 2.72, w: 3.2, h: 0.25,
    fontSize: 10, bold: true, color: C.teal, charSpacing: 1.2, margin: 0,
  });

  const flow = [
    ["1", "INPUT", "User, document,\nvoice or link"],
    ["2", "PROCESS", "Extract text,\nchunk and embed"],
    ["3", "STORE", "PostgreSQL,\npgvector, files"],
    ["4", "RETRIEVE", "Semantic search\n+ access filters"],
    ["5", "ANSWER", "LLM response\nwith sources"],
  ];
  flow.forEach((step, i) => {
    const x = 0.6 + i * 2.43;
    slide.addShape(pptx.ShapeType.ellipse, {
      x: x + 0.73, y: 3.15, w: 0.62, h: 0.62,
      fill: { color: i === 4 ? C.orange : C.teal },
      line: { transparency: 100 },
    });
    slide.addText(step[0], {
      x: x + 0.73, y: 3.27, w: 0.62, h: 0.22,
      fontSize: 13, bold: true, color: C.white, align: "center", margin: 0,
    });
    slide.addText(step[1], {
      x, y: 3.95, w: 2.08, h: 0.25,
      fontSize: 11, bold: true, color: C.navy, align: "center", margin: 0,
    });
    slide.addText(step[2], {
      x, y: 4.28, w: 2.08, h: 0.75,
      fontSize: 11, color: C.gray, align: "center", margin: 0,
    });
    if (i < flow.length - 1) {
      slide.addShape(pptx.ShapeType.chevron, {
        x: x + 2.12, y: 3.33, w: 0.25, h: 0.25,
        fill: { color: "AFC4D8" },
        line: { transparency: 100 },
      });
    }
  });

  slide.addShape(pptx.ShapeType.roundRect, {
    x: 0.6, y: 5.35, w: 12.1, h: 1.25,
    rectRadius: 0.06,
    fill: { color: C.cyan },
    line: { color: "B9E6E2", width: 1 },
  });
  slide.addText("Methodology", {
    x: 0.88, y: 5.62, w: 1.55, h: 0.28,
    fontSize: 13, bold: true, color: C.navy, margin: 0,
  });
  slide.addText("Define hierarchy  →  Build MVP  →  Add RAG and citations  →  Add RBAC  →  Pilot with clubs  →  Measure outcomes", {
    x: 2.35, y: 5.62, w: 9.95, h: 0.55,
    fontSize: 12, color: C.ink, margin: 0,
  });
  slide.addText("APIs / Tools: LLM API • embedding model • cloud object storage • Docker • institutional authentication", {
    x: 0.88, y: 6.13, w: 11.2, h: 0.25,
    fontSize: 10, color: C.gray, margin: 0,
  });
}

// Slide 4
{
  const slide = pptx.addSlide();
  addBackground(slide);
  addHeader(slide, "03  Feasibility and Viability", "A practical MVP with clear risk controls", 4);

  addCard(slide, 0.6, 1.48, 3.75, 2.05, "WHY OUR TEAM CAN BUILD IT",
    "• React/FastAPI and PostgreSQL skills\n• Open APIs and established RAG patterns\n• Modular MVP can be completed incrementally\n• [Add team-specific skills and experience]", C.teal, { fontSize: 12 });

  addCard(slide, 4.55, 1.48, 3.75, 2.05, "CHALLENGE 1",
    "AI may produce unsupported or irrelevant answers.",
    C.orange, { fontSize: 12 });
  slide.addText("MITIGATION", {
    x: 4.82, y: 2.52, w: 1.1, h: 0.22,
    fontSize: 9, bold: true, color: C.orange, margin: 0,
  });
  slide.addText("Retrieve approved sources first; return citations; allow verification and abstention.", {
    x: 4.82, y: 2.82, w: 3.15, h: 0.48,
    fontSize: 11, color: C.ink, margin: 0,
  });

  addCard(slide, 8.5, 1.48, 4.22, 2.05, "CHALLENGE 2",
    "Sensitive knowledge may be exposed or become outdated.",
    C.blue, { fontSize: 12 });
  slide.addText("MITIGATION", {
    x: 8.77, y: 2.52, w: 1.1, h: 0.22,
    fontSize: 9, bold: true, color: C.blue, margin: 0,
  });
  slide.addText("RBAC, access scopes, verification owners, expiry reminders and secret-restricted storage.", {
    x: 8.77, y: 2.82, w: 3.62, h: 0.48,
    fontSize: 11, color: C.ink, margin: 0,
  });

  slide.addText("RISK-REDUCING MVP", {
    x: 0.6, y: 4.05, w: 3.0, h: 0.28,
    fontSize: 10, bold: true, color: C.teal, charSpacing: 1.2, margin: 0,
  });

  const mvp = [
    ["PHASE 1", "Repository", "Upload • organize • search"],
    ["PHASE 2", "Trust", "RBAC • verification • expiry"],
    ["PHASE 3", "Intelligence", "Semantic search • RAG • citations"],
    ["PHASE 4", "Continuity", "Handover • onboarding • analytics"],
  ];
  mvp.forEach((item, i) => {
    const x = 0.6 + i * 3.03;
    slide.addShape(pptx.ShapeType.roundRect, {
      x, y: 4.45, w: 2.75, h: 1.45,
      rectRadius: 0.06,
      fill: { color: i === 3 ? C.paleOrange : C.light },
      line: { color: "DDE5EF", width: 1 },
    });
    slide.addText(item[0], {
      x: x + 0.18, y: 4.66, w: 1.2, h: 0.22,
      fontSize: 9, bold: true, color: i === 3 ? C.orange : C.teal, margin: 0,
    });
    slide.addText(item[1], {
      x: x + 0.18, y: 5.02, w: 2.3, h: 0.28,
      fontSize: 13, bold: true, color: C.navy, margin: 0,
    });
    slide.addText(item[2], {
      x: x + 0.18, y: 5.41, w: 2.3, h: 0.25,
      fontSize: 10, color: C.gray, margin: 0,
    });
  });

  slide.addText("Failure modes are designed out: cited answers, restricted access, clear ownership and review cycles.", {
    x: 0.6, y: 6.46, w: 12.1, h: 0.35,
    fontSize: 12, bold: true, color: C.navy, align: "center", margin: 0,
  });
}

// Slide 5
{
  const slide = pptx.addSlide();
  addBackground(slide);
  addHeader(slide, "04  Impact and Benefits", "Turn institutional memory into measurable continuity", 5);

  addCard(slide, 0.6, 1.48, 3.75, 3.05, "TARGET AUDIENCE",
    "Students and juniors\nClub and project leads\nFaculty coordinators\nCollege administrators\n\nImpact:\nFaster onboarding • less repeated work • stronger project continuity", C.teal);

  addCard(slide, 4.55, 1.48, 3.75, 3.05, "BENEFITS",
    "SOCIAL\nReduced frustration and knowledge inequality\n\nECONOMIC\nLess rework and faster project delivery\n\nTECHNICAL / ENVIRONMENTAL\nReusable assets, lower duplication and digital-first knowledge", C.blue);

  addCard(slide, 8.5, 1.48, 4.22, 3.05, "MEASURED THROUGH PILOTS",
    "Search time for a known answer\nOnboarding time for a new member\nRepeated problems and duplicate work\nKnowledge verification coverage\nHandover completion rate\n\nBaseline → after a 4–6 week pilot", C.orange);

  slide.addShape(pptx.ShapeType.roundRect, {
    x: 0.6, y: 4.82, w: 12.12, h: 1.65,
    rectRadius: 0.06,
    fill: { color: C.navy },
    line: { color: C.navy, width: 1 },
  });
  slide.addText("FUTURE SCOPE", {
    x: 0.9, y: 5.12, w: 1.8, h: 0.25,
    fontSize: 10, bold: true, color: C.teal, charSpacing: 1.2, margin: 0,
  });
  slide.addText("Integrate institutional SSO  •  support multi-campus tenants  •  add voice capture  •  build mobile/PWA access\nAutomated knowledge graphs  •  mentor matching  •  accreditation reporting  •  alumni knowledge network", {
    x: 0.9, y: 5.48, w: 11.45, h: 0.7,
    fontSize: 12, color: C.white, margin: 0,
  });
}

// Slide 6
{
  const slide = pptx.addSlide();
  addBackground(slide);
  addHeader(slide, "05  Research and References", "Sources, repository and demonstration", 6);

  addCard(slide, 0.6, 1.48, 7.05, 4.85, "REFERENCES",
    "• ACM CODENITE 2027 Idea Submission Problem Brief\n• [Title of source / research paper]: [Add link]\n• [Dataset / API documentation]: [Add link]\n• [Existing solution studied]: [Add link]\n\n\nKEY USER JOURNEY\nSenior uploads knowledge → System verifies and organizes → Senior graduates\n→ New member asks a question → RAG answers with sources → Team continues work",
    C.teal, { fontSize: 11 });

  slide.addShape(pptx.ShapeType.roundRect, {
    x: 7.92, y: 1.48, w: 4.8, h: 2.05,
    rectRadius: 0.06,
    fill: { color: C.light },
    line: { color: "DDE5EF", width: 1 },
  });
  slide.addText("PROJECT LINKS", {
    x: 8.22, y: 1.78, w: 2.0, h: 0.25,
    fontSize: 11, bold: true, color: C.navy, margin: 0,
  });
  slide.addText("GitHub\n[Add LegacyHub repository link]\n\nDemo\n[Add prototype link]", {
    x: 8.22, y: 2.18, w: 4.1, h: 1.05,
    fontSize: 12, color: C.ink, margin: 0,
  });

  slide.addShape(pptx.ShapeType.roundRect, {
    x: 7.92, y: 3.78, w: 4.8, h: 2.55,
    rectRadius: 0.06,
    fill: { color: C.navy },
    line: { color: C.navy, width: 1 },
  });
  slide.addText("THE ASK", {
    x: 8.22, y: 4.08, w: 1.2, h: 0.25,
    fontSize: 11, bold: true, color: C.teal, margin: 0,
  });
  slide.addText("Give your college team\none lasting source of truth.", {
    x: 8.22, y: 4.48, w: 4.1, h: 0.78,
    fontSize: 20, bold: true, color: C.white, margin: 0,
  });
  slide.addText("LegacyHub", {
    x: 8.22, y: 5.58, w: 2.5, h: 0.3,
    fontSize: 16, bold: true, color: C.orange, margin: 0,
  });
  slide.addText("Capture. Verify. Continue.", {
    x: 8.22, y: 5.92, w: 3.8, h: 0.25,
    fontSize: 11, color: "C7D5EB", margin: 0,
  });
}

const outputPath = "C:\\AI_Churn_Deployment_Capstone\\LegacyHub_ACM_CODENITE_2027.pptx";
pptx.writeFile({ fileName: outputPath });
