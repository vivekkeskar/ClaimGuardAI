from io import BytesIO
from datetime import datetime, timezone
from html import escape
from urllib.parse import urlsplit

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Table, TableStyle, HRFlowable
)

NAVY = colors.HexColor("#0F172A")
BLUE = colors.HexColor("#2563EB")
SLATE = colors.HexColor("#475569")
LIGHT = colors.HexColor("#F1F5F9")

TONES = {
    "SUPPORTED": "#047857",
    "FALSE": "#B91C1C",
    "MISLEADING": "#B45309",
    "PARTIALLY_TRUE": "#B45309",
    "UNVERIFIED": "#1D4ED8"
}


def safe(value):
    return escape(str(value if value is not None else ""))


def decorate(canvas, doc):
    w, h = A4

    canvas.setTitle("ClaimGuard AI - Investigation Report")
    canvas.setAuthor("ClaimGuard AI")

    canvas.setFillColor(NAVY)
    canvas.rect(0, h - 100, w, 100, fill=1, stroke=0)

    canvas.setFillColor(BLUE)
    canvas.roundRect(36, h - 65, 34, 34, 8, fill=1, stroke=0)

    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 12)
    canvas.drawCentredString(53, h - 52, "CG")

    canvas.setFont("Helvetica-Bold", 23)
    canvas.drawString(82, h - 45, "ClaimGuard AI")

    canvas.setFont("Helvetica", 9)
    canvas.setFillColor(colors.HexColor("#CBD5E1"))
    canvas.drawString(83, h - 62, "EVIDENCE INTELLIGENCE SYSTEM")

    canvas.setFillColor(BLUE)
    canvas.rect(0, h - 103, w, 3, fill=1, stroke=0)

    canvas.setStrokeColor(colors.HexColor("#CBD5E1"))
    canvas.line(36, 43, w - 36, 43)

    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(SLATE)
    canvas.drawString(36, 28, "ClaimGuard AI | Verify before you trust.")
    canvas.drawRightString(w - 36, 28, f"Page {doc.page}")


def generate_pdf(result):
    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        leftMargin=36,
        rightMargin=36,
        topMargin=122,
        bottomMargin=60
    )

    styles = {
        "title": ParagraphStyle(
            "Title", fontName="Helvetica-Bold",
            fontSize=25, leading=30,
            textColor=NAVY, spaceAfter=12
        ),
        "section": ParagraphStyle(
            "Section", fontName="Helvetica-Bold",
            fontSize=10, leading=15,
            textColor=BLUE, spaceBefore=14,
            spaceAfter=8, keepWithNext=True
        ),
        "claim": ParagraphStyle(
            "Claim", fontName="Helvetica-Bold",
            fontSize=15, leading=21,
            textColor=NAVY, spaceAfter=10
        ),
        "body": ParagraphStyle(
            "Body", fontSize=10, leading=16,
            textColor=NAVY, spaceAfter=8,
            splitLongWords=True
        ),
        "small": ParagraphStyle(
            "Small", fontSize=8, leading=12,
            textColor=SLATE, spaceAfter=6
        )
    }

    story = []

    def add(value, style="body"):
        story.append(Paragraph(safe(value), styles[style]))

    verdicts = (
        result.get("final_verdicts") or {}
    ).get("verdicts") or []

    total_sources = sum(
        len(v.get("citations") or [])
        for v in verdicts
    )

    add("Investigation Report", "title")
    add("FACT VERIFICATION | EVIDENCE INTELLIGENCE", "small")

    add(
        "Generated: " + datetime.now(timezone.utc).strftime(
            "%d %B %Y | %H:%M UTC"
        ),
        "small"
    )

    add("01 / ORIGINAL CLAIM", "section")
    add(result.get("claim", ""), "claim")

    metrics = [
        (f"{result.get('execution_time', 0)}s", "Execution"),
        (str(result.get("research_attempts", 0)), "Attempts"),
        (str(len(verdicts)), "Claims"),
        (str(total_sources), "Citations")
    ]

    table = Table(
        [
            [v for v, label in metrics],
            [label for v, label in metrics]
        ],
        colWidths=[doc.width / 4] * 4
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.5,
         colors.HexColor("#CBD5E1")),
        ("LINEAFTER", (0, 0), (2, -1), 0.5,
         colors.HexColor("#CBD5E1")),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 18),
        ("FONTSIZE", (0, 1), (-1, 1), 9),
        ("TEXTCOLOR", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 1), (-1, 1), SLATE),
        ("TOPPADDING", (0, 0), (-1, 0), 14),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 14)
    ]))

    story.append(table)
    story.append(Spacer(1, 10))

    add("02 / INVESTIGATION FINDINGS", "section")

    for index, item in enumerate(verdicts, 1):

        add(f"SUB-CLAIM {index:02d}", "section")
        add(item.get("claim", ""), "claim")

        verdict = str(item.get("verdict", "UNVERIFIED"))

        tone = TONES.get(verdict, "#1D4ED8")

        verdict_style = ParagraphStyle(
            f"Verdict{index}",
            parent=styles["claim"],
            textColor=colors.HexColor(tone)
        )

        verdict_card = Table(
            [
                [Paragraph("VERIFICATION OUTCOME", styles["small"])],
                [Paragraph(
                    safe(verdict.replace("_", " ")),
                    verdict_style
                )]
            ],
            colWidths=[doc.width]
        )

        verdict_card.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1),
             colors.HexColor("#F8FAFC")),
            ("LINEBEFORE", (0, 0), (0, -1), 4,
             colors.HexColor(tone)),
            ("BOX", (0, 0), (-1, -1), 0.5,
             colors.HexColor("#E2E8F0")),
            ("LEFTPADDING", (0, 0), (-1, -1), 16),
            ("TOPPADDING", (0, 0), (-1, 0), 12),
            ("BOTTOMPADDING", (0, -1), (-1, -1), 12)
        ]))

        story.append(verdict_card)
        story.append(Spacer(1, 8))

        add("EXECUTIVE FINDINGS", "section")
        add(item.get("explanation", ""))

        citations = item.get("citations") or []

        add(f"Source Citations ({len(citations)})", "section")

        if not citations:
            add("No reliable citations available.", "small")

        for number, source in enumerate(citations, 1):

            is_doc = source.get("source_type") == "document"

            kind = "DOCUMENT EVIDENCE" if is_doc else "WEB EVIDENCE"

            add(f"{number:02d} / {kind}", "small")

            story.append(Paragraph(
                f"<b>{safe(source.get('title', 'Unknown Source'))}</b>",
                styles["body"]
            ))

            add(
                f"Credibility: {source.get('credibility', 'N/A')} | "
                f"Stance: {source.get('stance', 'N/A')}",
                "small"
            )

            if is_doc:
                page = source.get("page")

                if isinstance(page, int) and page >= 0:
                    add(f"Page: {page + 1}", "small")

                add(
                    "Uploaded document - not independently verified.",
                    "small"
                )

            else:
                url = source.get("url")

                try:
                    parsed = urlsplit(url or "")
                    valid = (
                        parsed.scheme in ("http", "https")
                        and bool(parsed.hostname)
                    )
                except (ValueError, TypeError):
                    valid = False

                if valid:
                    story.append(Paragraph(
                        f'<link href="{safe(url)}" color="#2563EB">'
                        'View original source</link>',
                        styles["body"]
                    ))
                    add(url, "small")

            story.append(HRFlowable(
                width="100%",
                thickness=0.5,
                color=colors.HexColor("#E2E8F0"),
                spaceAfter=10
            ))

    add("03 / IMPORTANT NOTICE", "section")

    add(
        "AI-generated findings are based on retrieved evidence. "
        "Credibility ratings are heuristic assessments, not "
        "guarantees of accuracy. Independently verify important claims.",
        "small"
    )

    doc.build(
        story,
        onFirstPage=decorate,
        onLaterPages=decorate
    )

    return buffer.getvalue()
