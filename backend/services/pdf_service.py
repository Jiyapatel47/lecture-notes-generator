from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

def create_pdf(
    notes,
    filename="lecture_notes.pdf"
):

    pdf_path = f"generated_pdfs/{filename}"

    doc = SimpleDocTemplate(
        pdf_path
    )

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "Lecture Notes",
            styles["Title"]
        )
    )

    content.append(
        Spacer(1, 20)
    )

    lines = notes.split("\n")

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # Main Heading
        if line.startswith("## "):

            content.append(
                Paragraph(
                    line.replace("## ", ""),
                    styles["Heading1"]
                )
            )

        # Sub Heading
        elif line.startswith("### "):

            content.append(
                Paragraph(
                    line.replace("### ", ""),
                    styles["Heading2"]
                )
            )

        # Bullet Points
        elif line.startswith("* "):

            content.append(
                Paragraph(
                    f"• {line[2:]}",
                    styles["BodyText"]
                )
            )

        else:

            content.append(
                Paragraph(
                    line,
                    styles["BodyText"]
                )
            )

        content.append(
            Spacer(1, 6)
        )

    doc.build(content)

    return pdf_path