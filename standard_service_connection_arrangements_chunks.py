"""English-only RAG chunks describing CEB's service-connection diagrams.

Descriptions are based on the diagrams and their English labels. The source PDF
is linked in each chunk so users can view the original visual arrangement.
"""

SOURCE_URL = (
    "https://www.ceb.lk/front_img/"
    "17430633941.6_.-Annex-V-and-VI-Standard-Arrangement-for-Connecting-a-New-Service-Connection_.pdf"
)


STANDARD_SERVICE_CONNECTION_ARRANGEMENT_CHUNKS = [
    {
        "id": "CEB_SERVICE_CONNECTION_STANDARD_L_IRON_ARRANGEMENT",
        "content": (
            "Standard service-connection arrangement using an L-iron (PDF page 1):\n"
            "The diagram shows the service wire running from a supply pole to an "
            "L-iron fixed at the house roof edge, then continuing to the electricity "
            "meter on the outside wall of the house. The drawing labels the minimum "
            "clearance above ground for the service wire as 3.7 m and shows the "
            "meter at a height of 1.5 m. A detail view gives a 152 mm distance and "
            "a minimum height of 45 cm for the illustrated L-iron arrangement; the "
            "L-iron is labelled as 18 mm in diameter. The meter and load wire are "
            "also identified in the drawing.\n\n"
            "View the original diagram on PDF page 1: " + SOURCE_URL
        ),
        "metadata": {
            "source": SOURCE_URL,
            "document_title": "Standard Arrangement for Connecting a New Service Connection",
            "section": "Standard L-iron Arrangement",
            "topic": "Service wire route from supply pole to house using an L-iron",
            "pdf_page_start": 1,
            "pdf_page_end": 1,
        },
    },
    {
        "id": "CEB_SERVICE_CONNECTION_D_BRACKET_METAL_STRUCTURE",
        "content": (
            "Recommended service-connection arrangements using a D-bracket and "
            "metal structure (PDF page 2):\n"
            "The diagrams show the service wire coming from a supply pole to a "
            "D-bracket assembly at the house, with the meter shown on the outside "
            "wall. The D-bracket is attached to a metal structure anchored to the "
            "wall. Two illustrated versions are labelled I and II. The detail view "
            "identifies bolts and a metal structure, and marks 30 cm and 20 cm on "
            "the structure. Both house-side diagrams label a minimum service-wire "
            "height of 3.7 m. These are recommended alternatives shown in the PDF.\n\n"
            "View the original diagrams on PDF page 2: " + SOURCE_URL
        ),
        "metadata": {
            "source": SOURCE_URL,
            "document_title": "Standard Arrangement for Connecting a New Service Connection",
            "section": "Recommended D-bracket Arrangements",
            "topic": "D-bracket mounted on a metal structure anchored to the wall",
            "pdf_page_start": 2,
            "pdf_page_end": 2,
        },
    },
    {
        "id": "CEB_SERVICE_CONNECTION_D_BRACKET_WALL_FASCIA",
        "content": (
            "Recommended service-connection arrangement using a D-bracket on a "
            "wall or fascia (PDF page 3):\n"
            "The diagram shows the service wire from a supply pole reaching a "
            "D-bracket mounted on the house wall or fascia. The electricity meter "
            "is shown on the outside wall, and the service-wire clearance is labelled "
            "as a minimum of 3.7 m. Two fixing methods are illustrated: Method I "
            "shows an anchor bolt passing through a column; Method II shows the "
            "D-bracket fixed at the fascia, with a 16 mm hole identified in the "
            "detail. The PDF labels the fixing component as an anchor bolt.\n\n"
            "View the original diagram on PDF page 3: " + SOURCE_URL
        ),
        "metadata": {
            "source": SOURCE_URL,
            "document_title": "Standard Arrangement for Connecting a New Service Connection",
            "section": "Recommended D-bracket Wall or Fascia Arrangement",
            "topic": "Wall or fascia D-bracket fixing methods using anchor bolts",
            "pdf_page_start": 3,
            "pdf_page_end": 3,
        },
    },
]