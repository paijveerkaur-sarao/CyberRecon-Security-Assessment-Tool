from reportlab.platypus import SimpleDocTemplate
from reportlab.platypus import Paragraph
from reportlab.platypus import Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import darkblue
from reportlab.lib.units import inch
from datetime import datetime

def generate_pdf():

    styles = getSampleStyleSheet()

    title_style = styles["Heading1"]
    title_style.alignment = TA_CENTER
    title_style.textColor = darkblue

    heading_style = styles["Heading2"]

    normal_style = styles["Normal"]

    pdf = SimpleDocTemplate(
        "reports/CyberRecon_Report.pdf"
    )

    story = []

    story.append(
        Paragraph(
            "CyberRecon Security Assessment Report",
            title_style
        )
    )

    story.append(Spacer(1, 0.30 * inch))

    story.append(
        Paragraph(
            "Generated : " +
            datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            normal_style
        )
    )

    story.append(Spacer(1, 0.25 * inch))

    story.append(
        Paragraph("Complete Scan Report", heading_style)
    )

    story.append(Spacer(1, 0.15 * inch))

    try:

        with open(
            "reports/final_report.txt",
            "r"
        ) as file:

            lines = file.readlines()

            for line in lines:

                text = line.strip()

                if text == "":

                    story.append(
                        Spacer(1, 0.10 * inch)
                    )

                else:

                    text = (
                        text.replace("&", "&amp;")
                            .replace("<", "&lt;")
                            .replace(">", "&gt;")
                    )

                    story.append(
                        Paragraph(
                            text,
                            normal_style
                        )
                    )

    except FileNotFoundError:

        story.append(
            Paragraph(
                "Final report not found.",
                normal_style
            )
        )

    pdf.build(story)

    print("\nPDF Report Generated Successfully.")
