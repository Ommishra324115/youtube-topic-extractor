from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    ListFlowable,
    ListItem,
    Table,
    TableStyle
)

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch


def generate_pdf(playlist, filename):

    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    title_style.alignment = TA_CENTER

    heading_style = styles["Heading2"]

    normal_style = styles["BodyText"]

    doc = SimpleDocTemplate(filename)

    elements = []

    ai = playlist.get("ai", {})

    # ----------------------------------------
    # Title
    # ----------------------------------------

    elements.append(
        Paragraph(
            "AI Playlist Analysis Report",
            title_style
        )
    )

    elements.append(Spacer(1, 0.3 * inch))

    # ----------------------------------------
    # Basic Information Table
    # ----------------------------------------

    table_data = [

        ["Playlist", playlist.get("title", "N/A")],

        ["Creator", playlist.get("uploader", "N/A")],

        ["Videos", str(playlist.get("video_count", "N/A"))],

        ["Difficulty", ai.get("difficulty", "Unknown")],

        ["Estimated Duration", ai.get("estimated_duration", "Unknown")]

    ]

    table = Table(table_data, colWidths=[180, 300])

    table.setStyle(

        TableStyle([

            ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),

            ("GRID", (0, 0), (-1, -1), 1, colors.grey),

            ("BACKGROUND", (0, 0), (0, -1), colors.whitesmoke),

            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),

            ("TOPPADDING", (0, 0), (-1, -1), 8)

        ])

    )

    elements.append(table)

    elements.append(Spacer(1, 0.3 * inch))

    # ----------------------------------------
    # Summary
    # ----------------------------------------

    elements.append(
        Paragraph(
            "AI Summary",
            heading_style
        )
    )

    elements.append(

        Paragraph(

            ai.get("summary", "No summary available."),

            normal_style

        )

    )

    elements.append(Spacer(1, 0.25 * inch))

    # ----------------------------------------
    # Prerequisites
    # ----------------------------------------

    elements.append(

        Paragraph(

            "Prerequisites",

            heading_style

        )

    )

    prerequisites = ai.get("prerequisites", [])

    if prerequisites:

        pre_list = []

        for item in prerequisites:

            pre_list.append(

                ListItem(

                    Paragraph(item, normal_style)

                )

            )

        elements.append(

            ListFlowable(

                pre_list,

                bulletType="bullet"

            )

        )

    else:

        elements.append(

            Paragraph(

                "No prerequisites.",

                normal_style

            )

        )

    elements.append(Spacer(1, 0.25 * inch))

    # ----------------------------------------
    # Roadmap
    # ----------------------------------------

    elements.append(

        Paragraph(

            "Learning Roadmap",

            heading_style

        )

    )

    roadmap = ai.get("roadmap", [])

    if roadmap:

        roadmap_list = []

        for step in roadmap:

            roadmap_list.append(

                ListItem(

                    Paragraph(step, normal_style)

                )

            )

        elements.append(

            ListFlowable(

                roadmap_list,

                bulletType="1"

            )

        )

    else:

        elements.append(

            Paragraph(

                "Roadmap unavailable.",

                normal_style

            )

        )

    elements.append(Spacer(1, 0.25 * inch))

    # ----------------------------------------
    # Topics
    # ----------------------------------------

    elements.append(

        Paragraph(

            "AI Topics",

            heading_style

        )

    )

    topics = ai.get("topics", {})

    if topics:

        for category, items in topics.items():

            elements.append(

                Paragraph(

                    f"<b>{category}</b>",

                    normal_style

                )

            )

            topic_list = []

            for item in items:

                topic_list.append(

                    ListItem(

                        Paragraph(item, normal_style)

                    )

                )

            elements.append(

                ListFlowable(

                    topic_list,

                    bulletType="bullet"

                )

            )

            elements.append(Spacer(1, 10))

    else:

        elements.append(

            Paragraph(

                "No topics available.",

                normal_style

            )

        )

    # ----------------------------------------
    # Footer
    # ----------------------------------------

    elements.append(Spacer(1, 0.4 * inch))

    elements.append(

        Paragraph(

            "<b>Generated by AI Playlist Analyzer</b>",

            styles["Italic"]

        )

    )

    doc.build(elements)