"""RAG chunks for CEB's Instructions to Complete the Application document.

Content preserves the English instructions and examples. Each chunk keeps the
instruction number and corresponding application-form item number. Page metadata
uses the page numbers printed in the source document.
"""

INSTRUCTIONS_DOCUMENT_SOURCE_URL = (
    "https://www.ceb.lk/front_img/"
    "17549698631.2_.-Annex-I-Instructions-to-Complete-the-Application_.pdf"
)

NEW_CONNECTION_FORM_URL = (
    "https://www.ceb.lk/front_img/"
    "17549697891.1_.-Application-for-Obtaining-a-New-Electricity-Supply-"
    "Augmentation-of-Supply-and-Obtaining-a-Temporary-Service-Connection_.pdf"
)


def _chunk(
    chunk_id: str,
    topic: str,
    instruction_items: str,
    form_items: str,
    page_start: int,
    page_end: int,
    content: str,
) -> dict:
    return {
        "id": f"CEB_Electricity_Connection_APPLICATION_INSTRUCTIONS_{chunk_id}",
        "content": (
            f"{content}\n\nRelated application form: Application for Obtaining a New "
            "Electricity Supply / Augmentation of Supply / Obtaining a Temporary "
            f"Service Connection. Form URL: {NEW_CONNECTION_FORM_URL}"
        ),
        "metadata": {
            "source": INSTRUCTIONS_DOCUMENT_SOURCE_URL,
            "document_title": "Instructions to Complete the Application",
            "topic": topic,
            "instruction_items": instruction_items,
            "form_items": form_items,
            "related_form_url": NEW_CONNECTION_FORM_URL,
            "pdf_page_start": page_start,
            "pdf_page_end": page_end,
        },
    }


APPLICATION_INSTRUCTIONS_CHUNKS = [
    _chunk(
        "APPLICANT_DETAILS",
        "How to enter applicant name, address, identity, and contact details",
        "1-6",
        "1-6",
        1,
        2,
        "Application should be completed according to the instructions below. For "
        "Application Form Item 1, the Instructions to Complete the Application document says to write the applicant's "
        "full name as indicated on the National Identity Card and cross out the "
        "inapplicable title among Rev./Mr./Mrs./Miss. Example printed in the "
        "instructions: Dissanayaka Mudiyanselage Namal Dissanayaka. For Application "
        "Form Item 2, the Instructions to Complete the Application document says to write the applicant's name with initials in English "
        "block capitals, using one box for each letter. The printed initials example "
        "is D. M. N. DISSANAYAKA. For Application Form Item 3, the Instructions to Complete the Application document says to "
        "write the address of the premises where the new electricity supply is "
        "proposed in English block capitals, using one box for each letter. For "
        "Application Form Item 4, the Instructions to Complete the Application document says to specify an address only if letters need to be sent "
        "to another place until the new electricity account is opened. For Application "
        "Form Item 5, the Instructions to Complete the Application document says to write the applicant's National Identity Card number, "
        "using one box for each number. If a valid National Identity Card is not "
        "available, provide another valid document to prove identity. For Application "
        "Form Item 6, the Instructions to Complete the Application document says to provide the applicant's landline number, mobile "
        "number, and email address. The mobile number is used to send SMS notifications "
        "about service registration/application status, the estimated amount, future "
        "scheduled electricity interruptions in the applicant's area, long-term power "
        "outages, bill details, and payments. Enter the correct mobile number to "
        "receive these services.",
    ),
    _chunk(
        "PREVIOUS_ACCOUNT_AND_REQUEST_TYPE",
        "How to identify an existing account and select the service request type",
        "7-8",
        "7-8",
        2,
        3,
        "For Application Form Item 7, the Instructions to Complete the Application document says that if an electricity "
        "service connection was previously provided to the premises, state its "
        "electricity account number. For Application Form Item 8, the Instructions to Complete the Application document says to tick the "
        "box for the service required. Contact the nearest CEB Customer Service Center "
        "for further clarification if needed. For Form Item 8.1, select this for a "
        "connection that is permanent in nature. For Form Item 8.2, for an augmentation "
        "of an existing service, state the details of the existing service. Examples: "
        "if the existing supply is single-phase 30A, write 1P 30A and the existing "
        "account number; if it is three-phase 30A, write 3P 30A and the existing "
        "account number. For Form Item 8.3, state the period for which a temporary "
        "service connection is required. These connections are provided temporarily "
        "for a specified period according to need. Examples given are carnivals, "
        "short-duration functions, and funeral functions.",
    ),
    _chunk(
        "SUPPLY_TYPE_PURPOSE_AND_EQUIPMENT",
        "How to select supply type, purpose, time-of-use tariff, and equipment",
        "9-12",
        "9-12",
        3,
        4,
        "For Application Form Item 9, the Instructions to Complete the Application document says to tick the box for "
        "the type of electricity service connection for which you intend to apply. "
        "15A service connections are available only in Colombo City. For Application "
        "Form Item 10, the Instructions to Complete the Application document says to mark "
        "the box for the purpose of the new electricity supply. If the purpose is not "
        "in the list, write it in the relevant space on the application. The listed "
        "purposes are Residential; Hotel; Rice Mill / Chilli Mill; Pumping Station; "
        "Shop; Office; A welding workshop; Industrial; Religious; and Saw Mill / "
        "Stone Quarry. For Application Form Item 11, the Instructions to Complete the Application document says that if you wish to apply "
        "for the time-of-use tariff, mark the relevant check box. Under this tariff, "
        "electricity consumption is metered and billed according to three time slots: "
        "Day, Peak, and Off Peak. The units consumed in each period are billed at the "
        "approved tariff for that period. For Application Form Item 12, the Instructions to Complete the Application document says to "
        "state the list of equipment expected to be operated at the premises.",
    ),
    _chunk(
        "BOUNDARY_WALL_METER",
        "How to indicate boundary-wall meter installation",
        "13",
        "13",
        4,
        4,
        "For Application Form Item 13, the Instructions to Complete the Application document says to indicate "
        "whether the electricity meter for the new service connection is to be "
        "installed on the boundary wall.",
    ),
    _chunk(
        "LOCATION_AND_SERVICE_ROUTE",
        "How to provide premises location and service-route details",
        "14-17",
        "14-17",
        4,
        5,
        "For Application Form Item 14, the Instructions to Complete the Application document says that if the "
        "applicant knows the GPS coordinates of the premises where service is "
        "required, enter latitude and longitude in decimal form. The example is the "
        "CEB Head Office in Colombo 02; the printed coordinate digits are "
        "6 9 3 0 3 2 3 7 9 8 4 4 8 9 3. For Application Form Item 15, the "
        "Instructions to Complete the Application document says that if "
        "the GPS coordinates are not known, provide a clear outline of the route to "
        "reach the place where electricity supply is required. For Application Form "
        "Item 16, the Instructions to Complete the Application document says that if electricity connections have been obtained for other "
        "premises in the applicant's name, indicate those electricity account numbers. "
        "For Application Form Item 17, the Instructions to Complete the Application document says to specify if the service lines run "
        "through another person's land.",
    ),
    _chunk(
        "SUPPORTING_DOCUMENTS",
        "Which supporting documents to submit with the application",
        "18",
        "19",
        5,
        5,
        "For Application Form Item 19, Documents to be submitted, the Instructions to Complete the Application document says the "
        "applicant must submit one of the documents listed under "
        "document entry 1 and one of the documents listed under document entry 2 or "
        "document entry 3. Refer to item 19 of the linked application form for the "
        "document choices under entries 1, 2, and 3.",
    ),
    _chunk(
        "DECLARATION_AND_SIGNATURE",
        "What the applicant confirms when signing",
        "19",
        "20",
        5,
        5,
        "For Application Form Item 20, the Instructions to Complete the Application document says the applicant must certify "
        "that all information provided in the application is true and "
        "correct. If a service-line route laid across another person's land, house, or "
        "property has to be changed, the applicant agrees to pay the full cost of that "
        "change. The applicant also agrees to consume electricity without exceeding "
        "the contracted demand. The applicant must provide a full signature and date.",
    ),
]