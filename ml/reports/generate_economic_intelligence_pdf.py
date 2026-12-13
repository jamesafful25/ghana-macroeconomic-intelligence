from pathlib import Path
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle,
)
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
    Table,
    TableStyle,
    KeepTogether,
)


# ============================================================
# STEP 1: DEFINE PROJECT FILE PATHS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT
    / "ml"
    / "outputs"
    / "ghana_economic_intelligence_report.md"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "ml"
    / "outputs"
    / "ghana_economic_intelligence_report.pdf"
)


# ============================================================
# STEP 2: DEFINE DOCUMENT STYLES
# ============================================================

styles = getSampleStyleSheet()

styles.add(
    ParagraphStyle(
        name="ReportTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=24,
        leading=30,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#17365D"),
        spaceAfter=18,
    )
)

styles.add(
    ParagraphStyle(
        name="ReportSubtitle",
        parent=styles["Normal"],
        fontSize=12,
        leading=18,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#526477"),
    )
)

styles.add(
    ParagraphStyle(
        name="SectionHeading",
        parent=styles["Heading1"],
        fontSize=16,
        leading=21,
        textColor=colors.HexColor("#17365D"),
        spaceBefore=14,
        spaceAfter=9,
        keepWithNext=True,
    )
)

styles.add(
    ParagraphStyle(
        name="SubsectionHeading",
        parent=styles["Heading2"],
        fontSize=12,
        leading=16,
        textColor=colors.HexColor("#24527A"),
        spaceBefore=10,
        spaceAfter=6,
        keepWithNext=True,
    )
)

styles.add(
    ParagraphStyle(
        name="ReportBody",
        parent=styles["BodyText"],
        fontSize=9,
        leading=13,
        alignment=TA_LEFT,
        spaceAfter=7,
    )
)

styles.add(
    ParagraphStyle(
        name="ReportBullet",
        parent=styles["BodyText"],
        fontSize=9,
        leading=12,
        leftIndent=14,
        firstLineIndent=-9,
        spaceAfter=4,
    )
)

styles.add(
    ParagraphStyle(
        name="ReportTable",
        parent=styles["BodyText"],
        fontSize=7,
        leading=9,
    )
)


# ============================================================
# STEP 3: CONVERT MARKDOWN INLINE FORMATTING
# ============================================================

def format_inline_text(text):
    """
    Convert simple Markdown formatting into ReportLab markup.
    """

    text = text.replace("&", "&amp;")
    text = text.replace("<", "&lt;")
    text = text.replace(">", "&gt;")

    # Bold text: **text**
    text = re.sub(
        r"\*\*(.*?)\*\*",
        r"<b>\1</b>",
        text,
    )

    # Inline code: `text`
    text = re.sub(
        r"`(.*?)`",
        r'<font name="Courier">\1</font>',
        text,
    )

    return text


# ============================================================
# STEP 4: CONVERT MARKDOWN TABLES
# ============================================================

def convert_table(table_lines):
    """
    Convert Markdown table rows into a ReportLab Table.
    """

    table_data = []

    for line in table_lines:

        cells = [
            cell.strip()
            for cell in line.strip().strip("|").split("|")
        ]

        # Ignore Markdown separator rows such as |---|---|
        if all(
            re.fullmatch(r":?-{3,}:?", cell)
            for cell in cells
        ):
            continue

        formatted_cells = [
            Paragraph(
                format_inline_text(cell),
                styles["ReportTable"],
            )
            for cell in cells
        ]

        table_data.append(formatted_cells)

    if not table_data:
        return None

    column_count = max(
        len(row)
        for row in table_data
    )

    # Make every row have the same number of columns.
    for row in table_data:

        while len(row) < column_count:
            row.append("")

    report_table = Table(
        table_data,
        repeatRows=1,
        hAlign="LEFT",
    )

    report_table.setStyle(
        TableStyle(
            [
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, 0),
                    colors.HexColor("#17365D"),
                ),
                (
                    "TEXTCOLOR",
                    (0, 0),
                    (-1, 0),
                    colors.white,
                ),
                (
                    "FONTNAME",
                    (0, 0),
                    (-1, 0),
                    "Helvetica-Bold",
                ),
                (
                    "BACKGROUND",
                    (0, 1),
                    (-1, -1),
                    colors.HexColor("#F4F7FA"),
                ),
                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    0.4,
                    colors.HexColor("#C7D1DB"),
                ),
                (
                    "VALIGN",
                    (0, 0),
                    (-1, -1),
                    "TOP",
                ),
                (
                    "LEFTPADDING",
                    (0, 0),
                    (-1, -1),
                    5,
                ),
                (
                    "RIGHTPADDING",
                    (0, 0),
                    (-1, -1),
                    5,
                ),
                (
                    "TOPPADDING",
                    (0, 0),
                    (-1, -1),
                    5,
                ),
                (
                    "BOTTOMPADDING",
                    (0, 0),
                    (-1, -1),
                    5,
                ),
            ]
        )
    )

    return report_table


# ============================================================
# STEP 5: CONVERT MARKDOWN INTO REPORTLAB ELEMENTS
# ============================================================

def convert_markdown_to_elements(markdown_text):

    elements = []

    lines = markdown_text.splitlines()

    index = 0

    while index < len(lines):

        line = lines[index].strip()

        # Ignore blank lines.
        if not line:
            index += 1
            continue

        # ----------------------------------------------------
        # HEADINGS
        # ----------------------------------------------------

        if line.startswith("# "):

            heading = line[2:].strip()

            elements.append(
                Paragraph(
                    format_inline_text(heading),
                    styles["SectionHeading"],
                )
            )

            index += 1
            continue

        if line.startswith("## "):

            heading = line[3:].strip()

            elements.append(
                Paragraph(
                    format_inline_text(heading),
                    styles["SubsectionHeading"],
                )
            )

            index += 1
            continue

        if line.startswith("### "):

            heading = line[4:].strip()

            elements.append(
                Paragraph(
                    format_inline_text(heading),
                    styles["Heading3"],
                )
            )

            index += 1
            continue

        # ----------------------------------------------------
        # MARKDOWN TABLES
        # ----------------------------------------------------

        if line.startswith("|"):

            table_lines = []

            while (
                index < len(lines)
                and lines[index].strip().startswith("|")
            ):

                table_lines.append(
                    lines[index].strip()
                )

                index += 1

            report_table = convert_table(table_lines)

            if report_table:
                elements.append(report_table)
                elements.append(Spacer(1, 8))

            continue

        # ----------------------------------------------------
        # BULLET LISTS
        # ----------------------------------------------------

        if line.startswith("- ") or line.startswith("* "):

            bullet_text = line[2:].strip()

            elements.append(
                Paragraph(
                    "&#8226; "
                    + format_inline_text(bullet_text),
                    styles["ReportBullet"],
                )
            )

            index += 1
            continue

        # ----------------------------------------------------
        # NUMBERED LISTS
        # ----------------------------------------------------

        numbered_match = re.match(
            r"^(\d+)\.\s+(.*)",
            line,
        )

        if numbered_match:

            number = numbered_match.group(1)
            item_text = numbered_match.group(2)

            elements.append(
                Paragraph(
                    f"{number}. "
                    + format_inline_text(item_text),
                    styles["ReportBullet"],
                )
            )

            index += 1
            continue

        # ----------------------------------------------------
        # HORIZONTAL RULES
        # ----------------------------------------------------

        if line in ("---", "***", "___"):

            elements.append(
                Spacer(1, 8)
            )

            index += 1
            continue

        # ----------------------------------------------------
        # ORDINARY PARAGRAPHS
        # ----------------------------------------------------

        paragraph_lines = [line]

        index += 1

        while index < len(lines):

            next_line = lines[index].strip()

            if not next_line:
                break

            if (
                next_line.startswith("#")
                or next_line.startswith("|")
                or next_line.startswith("- ")
                or next_line.startswith("* ")
                or re.match(r"^\d+\.\s+", next_line)
            ):
                break

            paragraph_lines.append(next_line)

            index += 1

        paragraph_text = " ".join(paragraph_lines)

        elements.append(
            Paragraph(
                format_inline_text(paragraph_text),
                styles["ReportBody"],
            )
        )

    return elements


# ============================================================
# STEP 6: CREATE THE PDF PAGE DESIGN
# ============================================================

def add_page_number(canvas, document):

    canvas.saveState()

    page_width, page_height = A4

    # Footer line
    canvas.setStrokeColor(
        colors.HexColor("#C7D1DB")
    )

    canvas.setLineWidth(0.5)

    canvas.line(
        20 * mm,
        15 * mm,
        page_width - 20 * mm,
        15 * mm,
    )

    # Footer text
    canvas.setFont(
        "Helvetica",
        8,
    )

    canvas.setFillColor(
        colors.HexColor("#526477")
    )

    canvas.drawString(
        20 * mm,
        10 * mm,
        "Ghana Macroeconomic Intelligence System",
    )

    canvas.drawRightString(
        page_width - 20 * mm,
        10 * mm,
        f"Page {document.page}",
    )

    canvas.restoreState()


# ============================================================
# STEP 7: GENERATE THE PDF REPORT
# ============================================================

def generate_pdf_report():

    print("\nGENERATING ECONOMIC INTELLIGENCE PDF")

    # Confirm that the source report exists.
    if not INPUT_FILE.exists():

        raise FileNotFoundError(
            f"Markdown report not found: {INPUT_FILE}"
        )

    # Read the Markdown report.
    markdown_text = INPUT_FILE.read_text(
        encoding="utf-8"
    )

    print("Markdown report loaded successfully.")

    # Create the PDF document.
    document = SimpleDocTemplate(
        str(OUTPUT_FILE),
        pagesize=A4,
        rightMargin=20 * mm,
        leftMargin=20 * mm,
        topMargin=20 * mm,
        bottomMargin=22 * mm,
        title="Ghana Economic Intelligence Report",
        author="Ghana Macroeconomic Intelligence System",
    )

    # --------------------------------------------------------
    # BUILD DOCUMENT CONTENT
    # --------------------------------------------------------

    story = []

    # Title page
    story.append(
        Spacer(1, 45 * mm)
    )

    story.append(
        Paragraph(
            "GHANA MACROECONOMIC<br/>INTELLIGENCE REPORT",
            styles["ReportTitle"],
        )
    )

    story.append(
        Spacer(1, 8 * mm)
    )

    story.append(
        Paragraph(
            "Economic Indicators, Forecast Evaluation,<br/>"
            "Anomaly Detection and Risk Monitoring",
            styles["ReportSubtitle"],
        )
    )

    story.append(
        Spacer(1, 25 * mm)
    )

    story.append(
        Paragraph(
            "Historical Economic Intelligence Assessment",
            styles["ReportSubtitle"],
        )
    )

    story.append(
        Spacer(1, 5 * mm)
    )

    story.append(
        Paragraph(
            "Prepared using integrated economic data and "
            "statistical analysis",
            styles["ReportSubtitle"],
        )
    )

    story.append(PageBreak())

    # Convert the complete Markdown report.
    report_elements = convert_markdown_to_elements(
        markdown_text
    )

    story.extend(report_elements)

    # --------------------------------------------------------
    # BUILD PDF
    # --------------------------------------------------------

    document.build(
        story,
        onFirstPage=add_page_number,
        onLaterPages=add_page_number,
    )

    print("\nPDF GENERATION COMPLETED SUCCESSFULLY")

    print(f"Output file: {OUTPUT_FILE}")

    print(
        f"PDF size: {OUTPUT_FILE.stat().st_size:,} bytes"
    )


# ============================================================
# STEP 8: RUN THE GENERATOR
# ============================================================

if __name__ == "__main__":

    generate_pdf_report()