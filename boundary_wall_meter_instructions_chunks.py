"""One RAG chunk for page 1 of CEB's meter-location guidance PDF."""

SOURCE_URL = (
    "https://www.ceb.lk/front_img/"
    "17430633721.5_.-Annex-IV-Fixing-the-Meter-on-the-Boundary-Wall-or-Near-the-Gate_.pdf"
)

BOUNDARY_WALL_METER_INSTRUCTION_CHUNKS = [
    {
        "id": "CEB_BOUNDARY_WALL_METER_PAGE_1_INSTRUCTIONS",
        "content": (
            "Instructions for fixing the meter on the boundary wall or near the gate "
            "(PDF page 1):\n"
            "1. The height between the ground and the load wire must comply with the "
            "values stated in Government Gazette Notification No. 1975 dated "
            "13-07-2016.\n"
            "2. A suitable insulation method must be followed when the load wire is "
            "drawn above or below ground.\n"
            "3. A Residual Current Circuit Breaker (RCCB) must be installed as close "
            "as possible to the energy meter, regardless of the method used to lay "
            "the load wire.\n"
            "4. For these boundary-wall load-wire installation cases, prepare an "
            "investigation report with conclusions on requirements 1, 2, and 3, and "
            "submit it with certification from a Chartered Electrical Engineer.\n\n"
            "The inspection and test certificate template for underground or "
            "overhead low-voltage cables (load cable only) is on PDF pages 2-3 of "
            "this document. Open the PDF source link to view and download the "
            f"template: {SOURCE_URL}"
        ),
        "metadata": {
            "source": SOURCE_URL,
            "document_title": "Fixing the Meter on the Boundary Wall or Near the Gate",
            "section": "Meter Location and Load-Wire Safety",
            "topic": "Boundary-wall or near-gate meter installation requirements",
            "related_template_url": SOURCE_URL,
            "related_template_pages": "2-3",
            "pdf_page_start": 1,
            "pdf_page_end": 1,
        },
    },
]