from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak,
    KeepTogether
)

ROOT = Path(r"C:\Users\lalan\OneDrive\Desktop\New folder")
OUTPUT = ROOT / "CampusPe_QA_Submission_Pack" / "CampusPe_QA_Assignment_Submission.pdf"

NAVY = colors.HexColor("#183B56")
BLUE = colors.HexColor("#2166A5")
PALE_BLUE = colors.HexColor("#EAF3FA")
PALE_GREY = colors.HexColor("#F5F7F9")
AMBER = colors.HexColor("#FFF2CC")
GREEN = colors.HexColor("#E2F0D9")
RED = colors.HexColor("#FCE4D6")
TEXT = colors.HexColor("#1F2933")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="CoverTitle", parent=styles["Title"], fontName="Helvetica-Bold",
    fontSize=24, leading=29, textColor=NAVY, alignment=TA_CENTER, spaceAfter=12
))
styles.add(ParagraphStyle(
    name="CoverSub", parent=styles["Normal"], fontName="Helvetica",
    fontSize=11, leading=16, textColor=TEXT, alignment=TA_CENTER, spaceAfter=7
))
styles.add(ParagraphStyle(
    name="H1Q", parent=styles["Heading1"], fontName="Helvetica-Bold",
    fontSize=16, leading=21, textColor=NAVY, spaceBefore=12, spaceAfter=8
))
styles.add(ParagraphStyle(
    name="H2Q", parent=styles["Heading2"], fontName="Helvetica-Bold",
    fontSize=11, leading=14, textColor=BLUE, spaceBefore=9, spaceAfter=5
))
styles.add(ParagraphStyle(
    name="BodyQ", parent=styles["BodyText"], fontName="Helvetica",
    fontSize=9.2, leading=13, textColor=TEXT, spaceAfter=6
))
styles.add(ParagraphStyle(
    name="SmallQ", parent=styles["BodyText"], fontName="Helvetica",
    fontSize=7.8, leading=10.5, textColor=TEXT, spaceAfter=3
))
styles.add(ParagraphStyle(
    name="SmallHeader", parent=styles["BodyText"], fontName="Helvetica-Bold",
    fontSize=7.8, leading=10.5, textColor=colors.white, spaceAfter=0
))
styles.add(ParagraphStyle(
    name="Callout", parent=styles["BodyText"], fontName="Helvetica-Bold",
    fontSize=9.2, leading=13, textColor=NAVY, backColor=PALE_BLUE,
    borderColor=colors.HexColor("#B8D7EE"), borderWidth=0.7, borderPadding=8,
    spaceBefore=6, spaceAfter=10
))

def p(text, style="BodyQ"):
    return Paragraph(text, styles[style])

def table(rows, widths, header=True, font_size=7.5):
    converted = [
        [p(str(cell), "SmallHeader" if header and row_number == 0 else "SmallQ") for cell in row]
        for row_number, row in enumerate(rows)
    ]
    t = Table(converted, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    commands = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#CAD5DF")),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("BACKGROUND", (0, 1), (-1, -1), colors.white),
    ]
    if header:
        commands += [
            ("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ]
    t.setStyle(TableStyle(commands))
    return t

def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#D5DEE6"))
    canvas.line(doc.leftMargin, 13 * mm, A4[0] - doc.rightMargin, 13 * mm)
    canvas.setFillColor(colors.HexColor("#617080"))
    canvas.setFont("Helvetica", 7.5)
    canvas.drawString(doc.leftMargin, 8 * mm, "CampusPe Software Testing Internship - Round 1 QA Submission")
    canvas.drawRightString(A4[0] - doc.rightMargin, 8 * mm, f"Page {doc.page}")
    canvas.restoreState()

doc = SimpleDocTemplate(
    str(OUTPUT), pagesize=A4, rightMargin=16 * mm, leftMargin=16 * mm,
    topMargin=17 * mm, bottomMargin=20 * mm,
    title="CampusPe QA Assignment Submission"
)

story = []
story += [Spacer(1, 28 * mm), p("CampusPe", "CoverTitle"),
          p("Software Testing Internship - Round 1", "CoverSub"),
          Spacer(1, 4 * mm), p("QA Assignment Submission", "CoverTitle"),
          Spacer(1, 8 * mm),
          p("Testing environment: https://preprod-5927.campuspe.com/", "CoverSub"),
          p("Prepared: 2 December 2026", "CoverSub"),
          Spacer(1, 13 * mm),
          p("Scope: pre-production testing only. No production actions, intrusive scanning, real job applications, or unauthorised access were performed.", "Callout"),
          p("This report separates verified findings from planned coverage. It is intentionally evidence-led: unavailable workflows are marked Blocked rather than represented as completed.", "CoverSub"),
          PageBreak()]

story += [p("1. Executive Summary", "H1Q"),
          p("The CampusPe pre-production public application shell was assessed within the permitted scope. A safe public smoke check confirmed that the supplied root URL returned HTTP 200 and rendered the expected CampusPe application metadata. The project includes functional, negative, boundary, exploratory, integration, regression, usability, compatibility, API, authentication, and automation coverage.", "BodyQ"),
          p("No confirmed product defect is reported in this version because authenticated and interactive flows could not be executed without authorised accounts, a controlled browser session, and an approved API contract. This is a limitation of evidence, not an assertion that the product is defect-free.", "Callout"),
          p("2. Test Objective", "H1Q"),
          p("Evaluate product quality, reliability, usability, and access-control behaviour for CampusPe by validating critical journeys, documenting reproducible defects, and making practical release-readiness recommendations.", "BodyQ"),
          p("3. Scope and Approach", "H1Q"),
          table([
              ["Area", "Coverage approach"],
              ["Authentication and access control", "Registration, login, logout, expired sessions, invalid credentials, and direct protected-route access using authorised synthetic roles."],
              ["Candidate journey", "Profile persistence and validation; job discovery; filters; details; saved items; approved draft application flow only."],
              ["Quality attributes", "Keyboard navigation, form labels/errors, responsive layouts, cross-browser critical paths, loading/empty/error states."],
              ["API", "Authorised auth, profile, jobs/catalog, validation, unauthenticated response, and UI/API consistency checks."],
              ["Automation", "Five Playwright scenarios: public smoke, login, logout/session protection, profile persistence, and search-filter reset."],
          ], [36*mm, 140*mm]),
          p("Out of scope: production, real applications, high-volume/load testing, intrusive scans, destructive changes, and any unapproved role or route.", "SmallQ"),
          PageBreak()]

story += [p("4. Test Cases and Execution", "H1Q"),
          p("The accompanying TEST_CASES.csv contains 31 test cases spanning smoke, authentication, access control, profile, discovery, saved items, approved application draft, API, usability/accessibility, responsive compatibility, and resilience testing.", "BodyQ"),
          table([
              ["Metric", "Result"],
              ["Planned test cases", "31"],
              ["Passed", "1 - public root reachability smoke"],
              ["Failed", "0"],
              ["Blocked", "4 - required authorisation/API documentation unavailable"],
              ["Not executed", "26 - pending authorised interactive testing"],
              ["Confirmed defects", "0"],
          ], [70*mm, 106*mm]),
          p("Verified smoke evidence", "H2Q"),
          table([
              ["Check", "Observed result", "Status"],
              ["Public application shell", "Safe GET to the supplied pre-production root returned HTTP 200. The HTML title identified CampusPe jobs, internships and colleges.", "Pass"],
              ["Primary front-end asset", "The referenced public JavaScript asset was retrieved successfully.", "Pass"],
              ["Playwright public smoke", "Passed in Chromium and mobile-Chrome project configurations.", "Pass"],
          ], [43*mm, 105*mm, 28*mm]),
          p("5. Automation", "H1Q"),
          p("The included Playwright project is installable and its five scenarios are discovered across desktop Chromium and mobile-Chrome configurations. The public smoke scenario ran successfully. The four authenticated scenarios are deliberately guarded by RUN_AUTHORISED_TESTS=true and remain skipped until an authorised synthetic account and stable selectors are supplied. This prevents false passing results or unauthorised interaction.", "BodyQ"),
          p("Run instructions and a double-click Windows runner are included in automation/README.md and automation/RUN_AUTOMATION.bat.", "SmallQ"),
          PageBreak()]

story += [p("6. API Test Coverage", "H1Q"),
          p("An import-ready Postman collection and environment are included. The collection is intentionally non-runnable until CampusPe provides authorised route paths, a synthetic token, and contract expectations. It covers authorised reads, protected-route rejection without credentials, and safe validation-error handling.", "BodyQ"),
          table([
              ["API scenario", "Expected validation", "Current status"],
              ["Authorised profile read", "Documented success code, JSON schema, expected data only", "Blocked"],
              ["Authorised jobs/catalog read", "Documented success code, result/empty state consistency", "Blocked"],
              ["Protected route without credentials", "401 or 403 and no account data exposure", "Blocked"],
              ["Documented invalid payload", "Safe 4xx with actionable error and no server stack trace", "Blocked"],
          ], [49*mm, 87*mm, 40*mm]),
          p("7. UI/UX and Compatibility", "H1Q"),
          p("The checklist covers navigation clarity, form validation, loading/empty/error states, keyboard operation, visible focus, labels and error association, contrast/readability, 360px mobile, 768px tablet, latest Chrome/Edge/Firefox, and mobile browser smoke. Interactive evidence collection is blocked until a browser session and authorised account are provided.", "BodyQ"),
          p("8. Defect Reporting", "H1Q"),
          p("No defect has been submitted without reproducible evidence. The included bug template captures environment, preconditions, exact steps, expected vs actual result, severity, priority, user impact, screenshots/video, and redacted logs. Confirmed issues should be assigned a severity from Blocker to Low and a delivery priority from P0 to P3.", "BodyQ"),
          p("9. Limitations and Recommendations", "H1Q"),
          table([
              ["Limitation", "Recommendation"],
              ["No authorised candidate, recruiter, or admin accounts", "Provide a synthetic-account role matrix and safe test-data guidance."],
              ["No approved API collection/contract", "Provide Swagger or a Postman collection with authorised pre-production routes."],
              ["No interactive browser session for visual evidence", "Enable a controlled browser session to execute UI, accessibility, responsive, and cross-browser tests."],
              ["Selectors not verified against live authenticated UI", "Add stable data-testid attributes for critical workflows."],
          ], [75*mm, 101*mm]),
          p("10. Release Recommendation", "H1Q"),
          p("No Go/No-Go decision is recommended yet. The public application is reachable, but critical business flows, role boundaries, and API behaviour have not been evidenced. Complete the blocked authorised tests, attach outcomes, then reassess open high-severity issues before making a release decision.", "Callout"),
          p("Attached package contents: test plan; 31-case execution sheet; bug-report template; execution log; API report; import-ready Postman collection/environment; UI/UX checklist; Playwright source, runner, HTML report, and setup instructions; final QA summary; AI-usage disclosure; submission checklist.", "SmallQ")]

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUTPUT)
