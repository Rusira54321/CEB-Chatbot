"""English-only RAG chunks for CEB's Guidelines to Obtain a New Service Connection.

The English guidance and examples are retained and grouped by topic.
Page metadata uses the page numbers printed in the PDF.
"""

GUIDELINES_SOURCE_URL = (
    "https://www.ceb.lk/front_img/"
    "17549699591.3_.-Annex-II-Guidelines-to-Obtain-a-New-Service-Connection_.pdf"
)

RIGHT_OF_WAY_FORM_URL = (
    "https://www.ceb.lk/front_img/"
    "17549700141.4_.-Annex-III-Obtaining-right-of-way-English_.pdf"
)

METER_LOCATION_GUIDANCE_URL = (
    "https://www.ceb.lk/front_img/"
    "17430633721.5_.-Annex-IV-Fixing-the-Meter-on-the-Boundary-Wall-or-Near-the-Gate_.pdf"
)

STANDARD_CONNECTION_ARRANGEMENT_URL = (
    "https://www.ceb.lk/front_img/"
    "17430633941.6_.-Annex-V-and-VI-Standard-Arrangement-for-Connecting-a-New-Service-Connection_.pdf"
)


def _chunk(
    chunk_id: str,
    topic: str,
    page_start: int,
    page_end: int,
    content: str,
    related_documents: str = "",
) -> dict:
    if related_documents:
        content = f"{content}\n\nRelated documents: {related_documents}"

    return {
        "id": f"CEB_NEW_SERVICE_CONNECTION_GUIDELINES_{chunk_id}",
        "content": content,
        "metadata": {
            "source": GUIDELINES_SOURCE_URL,
            "document_title": "Guidelines to Obtain a New Service Connection",
            "section": "New Electricity Service Connection",
            "topic": topic,
            "related_documents": related_documents,
            "pdf_page_start": page_start,
            "pdf_page_end": page_end,
        },
    }


NEW_SERVICE_CONNECTION_GUIDELINES_CHUNKS = [
    _chunk(
        "ELIGIBILITY_AND_SUPPORTING_DOCUMENTS",
        "Who may apply and which identity or premises documents may be submitted",
        1,
        2,
        "The owner, the occupant, or those carrying out business or "
        "industry at a premises are eligible to apply for a new electricity service "
        "connection.\n"
        "To verify the applicant's identity, it is mandatory to present "
        "the applicant's National Identity Card (NIC) with a copy. If the NIC is not "
        "available, a passport or driving licence with a photocopy is required.\n"
        "To verify ownership or residence, presenting any one of the following "
        "documents is sufficient:\n"
        "- If the applicant is the lawful owner of the premises, the title deed of "
        "the premises.\n"
        "- If the applicant is a resident (occupier), lessee, or living on rent, the "
        "lease agreement or rent agreement.\n"
        "- The Certificate of Conformity (COC) issued by the relevant local "
        "authority.\n"
        "- The Assessment Notice issued by the relevant local Authority.\n"
        "- The National Identity Card (NIC) which has the address of the premises "
        "where the electricity connection is requested.\n"
        "- A utility bill for the relevant premises, not more than 3 months old, "
        "which indicates the applicant's name and address (for example, a telephone "
        "or water bill).\n"
        "- A certificate indicating the applicant's name and address in the "
        "electoral register under the relevant premises.\n"
        "- Any other document to prove ownership or occupancy of the premises.",
    ),
    _chunk(
        "WIRING_RIGHT_OF_WAY_AND_COMPLIANCE",
        "Internal wiring, right-of-way consent, and electrical compliance reports",
        2,
        3,
        "Internal wiring should be completed according to the wiring "
        "standards. Electricity supply will only be given if the wiring is according "
        "to standards.\n"
        "If the applicant's electricity service line needs to be "
        "erected over other people's land, the applicant must obtain consent from the "
        "owners or occupants of all such lands by completing and submitting the right "
        "of way form with the application. Complete a separate form for each land "
        "owner or occupant. Use photocopies of the form if more than one is required.\n"
        "For all three-phase connections, and for single-phase "
        "connections that CEB identifies for safety reasons, submit with the "
        "application a compliance test report issued by a Chartered Electrical "
        "Engineer registered with CEB for the relevant year. The list of registered "
        "Chartered Electrical Engineers can be obtained from the respective Consumer "
        "Service Center or the Chief / Area Electrical Engineer's office.",
        related_documents=(
            "Right-of-way form: " + RIGHT_OF_WAY_FORM_URL
        ),
    ),
    _chunk(
        "METER_SERVICE_WIRE_AND_VEGETATION",
        "Meter placement, service-wire clearance, and vegetation responsibilities",
        3,
        4,
        "Since meter readings are taken monthly, for the convenience of "
        "the customer and CEB employees, it is encouraged to fix the meter on the "
        "boundary wall or near the gate, as shown in the meter-location guidance.\n"
        "The meter location should be 1 1/2 m above ground level, "
        "easily accessible, and not exposed to rain, sunlight, or any other wet "
        "conditions.\n"
        "Install an L iron to keep a minimum clearance of 3.7 m above "
        "ground level for the service wire, as shown in the standard arrangement. If "
        "this arrangement is not possible at the premises, a CEB-prescribed "
        "alternative installation method can be followed.\n"
        "The applicant is responsible for clearing any vegetation on "
        "the land along the proposed service-wire route. After the connection is "
        "provided, the customer is responsible for keeping trees and branches clear "
        "of the service wire. If CEB removes vegetation that interferes with the "
        "wire, the customer must bear the relevant costs incurred.",
        related_documents=(
            "Meter placement: " + METER_LOCATION_GUIDANCE_URL + "; "
            "standard connection arrangements for the L-iron and alternative "
            "installation method (Annexures 5 and 6): "
            + STANDARD_CONNECTION_ARRANGEMENT_URL
        ),
    ),
    _chunk(
        "SECURITY_DEPOSIT_AND_PAYMENTS",
        "Security deposit, payment receipt, connection costs, and revised payments",
        4,
        5,
        "The customer must pay the security deposit as informed by CEB. "
        "Keep the original Payment Identification Voucher (PIV) safely until the "
        "supply is terminated. When terminating the account or changing account "
        "ownership, submit the original PIV. CEB will consider repayment of the "
        "security deposit after deducting any dues.\n"
        "After paying the estimated amount for the service connection "
        "and the security deposit, the customer will not have to pay any other amount. "
        "All materials and labour required to provide the service connection will be "
        "borne by CEB.\n"
        "If there is a revised payment after the estimated amount and "
        "security deposit have been paid, only the relevant Chief / Area Electrical "
        "Engineer will issue written notice to that effect.",
    ),
]