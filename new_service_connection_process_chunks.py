"""One RAG chunk for CEB's new service connection procedure."""

SOURCE_URL = "https://www.ceb.lk/front_img/1754970119New-Connection-English-c1_mp.pdf"

NEW_SERVICE_CONNECTION_PROCESS_CHUNKS = [
    {
        "id": "CEB_NEW_SERVICE_CONNECTION_APPLICATION_PROCESS",
        "content": (
            "Procedure for obtaining a new electricity service connection:\n"
            "Submit the new service application. CEB verifies the applicant's identity "
            "and legal ownership or occupancy of the premises. If these documents are "
            "not accepted, resubmit the documents for verification. Once verified, "
            "receive the reference SMS (ANC). CEB then informs the applicant by SMS "
            "about the site visit.\n"
            "CEB visits the premises and checks site compliance. If the site does not "
            "comply, the applicant must make the necessary corrections and pay the "
            "reinspection charge; the site visit is then arranged again. If the site "
            "complies, submit the engineer's certificate if required.\n"
            "Receive an SMS with the estimated cost within 10 working days. Make the "
            "payment and sign the agreement. CEB then provides the electricity "
            "connection.\n\n"
            "Official source for reference: " + SOURCE_URL
        ),
        "metadata": {
            "source": SOURCE_URL,
            "document_title": "Procedure of Obtaining a New Service Connection",
            "section": "New Electricity Service Connection Procedure",
            "topic": "Application verification, site inspection, payment, and connection",
            "pdf_page_start": 1,
            "pdf_page_end": 1,
        },
    },
]
