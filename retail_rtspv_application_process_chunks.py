"""One RAG chunk describing CEB's Retail RTSPV application process."""

SOURCE_URL = "https://www.ceb.lk/front_img/1754970593RTSPV-English-c1_mp.pdf"

RETAIL_RTSPV_APPLICATION_PROCESS_CHUNKS = [
    {
        "id": "CEB_RETAIL_RTSPV_APPLICATION_PROCESS",
        "content": (
            "Retail RTSPV application process:\n"
            "The tariff customer applies with the expected RTSPV capacity and provides "
            "proof of ownership of the electricity account (NIC, passport, or driving "
            "licence). The application can be submitted online through "
            "http://cebcare.ceb.lk or manually to the Area Office using Annex 1. Pay "
            "the clearance processing fee at a CEB payment counter, People's Bank, "
            "or online. CEB then inspects the site to determine whether the requested "
            "RTSPV capacity can be connected to the grid. If it cannot be connected, "
            "a rejection letter is issued. If it can be connected, the customer "
            "receives the RTSPV clearance within 14 working days; the clearance is "
            "valid for 3 months.\n"
            "Install the RTSPV system. If installation cannot be completed within "
            "the 3-month clearance period, obtain a free 3-month extension and "
            "continue the installation. Once installation can be completed within "
            "the clearance period, submit the connection application to the Area "
            "Office with the requirements in Attachment 1. CEB conducts a site "
            "inspection for the connection estimate. Pay the connection fee. CEB "
            "connects the system to the grid after verifying the inverter settings, "
            "and the customer signs the agreement.\n\n"
            "Official process source: " + SOURCE_URL
        ),
        "metadata": {
            "source": SOURCE_URL,
            "document_title": "Retail RTSPV Application Process",
            "section": "Retail RTSPV Application Process",
            "topic": "RTSPV clearance, installation, grid-connection application, and connection",
            "pdf_page_start": 1,
            "pdf_page_end": 1,
        },
    },
]
