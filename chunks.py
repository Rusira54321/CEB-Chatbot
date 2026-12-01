
"""
CEB New Customer - Four RAG Chunks
Source: https://www.ceb.lk/get-connection/en

Each chunk contains:
- chunk_id
- chunk_name
- content
"""

APPLICABILITY = (
    "This information is applicable if you fall under Domestic purpose "
    "or Religious purpose with electricity supply demand less than 42kVA. "
    "If your demand is more than 42kVA, please contact the Commercial "
    "Engineer at the respective Provincial Deputy General Manager's Office."
)

chunks = [

    {
        "chunk_id": "CEB_GET_CONNECTION_001",
        "chunk_name": "Pre-requisites to Get an Electricity Connection",
        "Source": "https://www.ceb.lk/get-connection/en",
        "content": f"""
Pre-requisites to Get an Electricity Connection

Applicability: {APPLICABILITY}

If the service lines are to be laid over a third-party land, written permission of that land owner should be obtained. A form is issued along with the service application for this purpose. If there is more than one such land, separate forms from each third-party land owner should be obtained. Extra forms for this purpose should be copied by the applicant. Each duly filled form for granting permission for laying the service line should be signed in front of the GS of the division and certified by the Divisional Secretariat.

The applicant should bear the responsibility of laying service wires over a third-party land. Producing illicit documents and/or incorrect information will cause the disconnection of the service and CEB will not be responsible for any loss occurring in such cases. Charges for any deviation of the service-line laying route should be borne by the applicant.

The applicant has to clear the way leaves along the route where the service line is to be drawn. The cost for way-leave clearing is not included in the estimate. The applicant should finish the way-leave clearing before the CEB staff arrive to provide the service connection.

Construction of the building should have been completed and the internal wiring/electrical installation should have been completed according to the wiring regulations (IEE 16). All plug points should connect to the earth properly through an earth pipe. The diameter and length of the earth pipe should be at least 2 inches and 6 feet respectively. A trip switch and a main switch should be installed properly.

Special attention should be given to the place where the electricity meter is installed. It should be a place outside the building where the meter reader can access it easily. The meter should be installed so that it is protected from direct sunlight and rain for its durability.

Four pieces of wood should be attached to the wall where the meter is to be installed, as shown in Figure 1, at a height of 5 feet and 6 inches above ground level for installation of the electricity meter.

An L-iron should be installed directly above the place of the meter. The height from ground level to the top of the L-iron should be at least 2.8m. It should be 3.7m for a main road. The load wire should have an excess length of 1.5 feet at the place of the meter.
"""
    },

    {
        "chunk_id": "CEB_GET_CONNECTION_002",
        "chunk_name": "Required Documents to Get an Electricity Connection",
        "Source": "https://www.ceb.lk/get-connection/en",
        "content": f"""
Required Documents to Get an Electricity Connection

Applicability: {APPLICABILITY}

The owner or the occupier of the building should submit the following documents along with the duly filled application when applying for a new service connection.

Identification Document:

A photocopy of the National Identity Card, Passport, or any other valid identification document.

Neighbouring Electricity Bill:

A copy of an electricity bill of a neighbouring place to the building for which electricity supply is applied should be attached to the application, if possible, in order to avoid unnecessary delays in issuing the electricity bill.

Documents to Verify Ownership or Occupancy:

To verify the ownership or occupancy of the applicant, presenting any one of the following documents is sufficient:

1. Deed of the relevant premises.
2. Tax deed of the relevant premises.
3. Permit if authorized by a government institution.
4. Other legal title assigned.
5. Assessment payment receipt.
6. A bill issued from another utility provider to the relevant premises (Telephone, Water bills, etc.).
7. Bank statement stating the address of the premises.
8. Certificate issued by the Grama Niladhari and attested by GS based on legal ownership, occupancy, or electoral register.
9. Any document to prove ownership or occupancy.
10. National Identity Card mentioning the address of the premises where the electricity supply is applied.
11. Certificate of Conformity (CoC) issued from a Local Government institute.
"""
    },

    {
        "chunk_id": "CEB_GET_CONNECTION_003",
        "chunk_name": "Electricity Connection Application Process, Fees and Cost",
        "Source": "https://www.ceb.lk/get-connection/en",
        "content": f"""
Electricity Connection Application Process, Fees and Cost

Applicability: {APPLICABILITY}

How to Apply:

Hand over the duly filled application form along with the supporting documents to the closest Consumer Service Centre (CSC) or submit the application online. The application form issued by the CEB should be filled and signed by the applicant himself/herself.

Application Fee and Submission Time:

The application is issued free of charge.

Application submission time is on weekdays from 09:00 to 15:00 hrs.

Cost for Obtaining Service:

Once the application is filled and submitted, an estimate will be prepared. After the estimate is prepared and approved, the CSC will issue a voucher for payments.

Payments can be made at People's Bank or POS counters of CEB. Any payments, including bill payments, can be made easily at the counters opened at the respective Area Engineer's Office.

The applicant is required to sign an Agreement with CEB.

Time to Provide Service:

Around two weeks.
"""
    },

    {
        "chunk_id": "CEB_GET_CONNECTION_004",
        "chunk_name": "Other Things to Note",
        "Source": "https://www.ceb.lk/get-connection/en",
        "content": f"""
Other Things to Note When Obtaining an Electricity Connection

Applicability: {APPLICABILITY}

The relevant Area Engineer of CEB or his representative will carry out necessary tests, and the service connection is provided only after approval is granted for the electrical installation. If the electrical installation is not done according to the required manner, the CEB staff or the contractor may not provide the service connection. In such a case, you should inform CEB again after proper completion of the installation.

The applicant will have to bear the additional costs of revisits as per approved charges and rates. If any risk is identified, approval for the service connection is not granted. Service connection is not provided if the building has been constructed using any inflammable material. Therefore, the service connection is not provided if the roof of the building is finished with cadjan (coconut leaves) or similar material.

Please inform any problem related to providing the electricity service connection by CEB staff or the contractor to the Electrical Superintendent or to the Area Engineer as soon as possible. You can meet the Electrical Superintendent or the Area Engineer on Monday mornings and Wednesday mornings for any inquiry.

If you do not receive the electricity bill within three months after obtaining the service connection, please inform the Area Office in writing or be present with documents provided by CEB when providing the service connection.

If you apply for a three-phase supply for an industry, the possibility of providing a service connection is examined. You should purchase any equipment only after informing the possibility of providing the service connection.

Customers who are planning to install rooftop solar panels (RTSPV) are kindly requested to obtain the clearance using the app on this website before the installation of solar panels.
"""
    }

]


