"""Topic-based, minimally rephrased chunks from CEB's Allowed Charges for 2025.

Charges, units, conditions, and exceptions follow the PDF. Tables are expressed
in readable text while retaining their original values and relationships.
Page metadata uses printed annex page numbers; the cover is not counted.
"""

SOURCE_URL = (
    "https://ceb.lk/front_img/img_reports/"
    "1742278265ALLOWED_CHARGES_FOR_2025.pdf"
)


def _chunk(chunk_id: str, section: str, topic: str, page_start: int,
           page_end: int, content: str) -> dict:
    return {
        "id": f"CEB_ALLOWED_CHARGES_2025_{chunk_id}",
        "content": content,
        "metadata": {
            "source": SOURCE_URL,
            "document_title": "Allowed Charges for 2025",
            "year": 2025,
            "section": section,
            "topic": topic,
            "pdf_page_start": page_start,
            "pdf_page_end": page_end,
        },
    }


ALLOWED_CHARGES_2025_CHUNKS = [
    _chunk(
        "SCOPE_AND_TERMS", "Preamble", "Preamble and abbreviations", 1, 1,
        "ALLOWED CHARGES FOR 2025 - CEYLON ELECTRICITY BOARD (CEB). Distribution "
        "and Supply License Nos: EL/D/25-03, EL/D/25-04, EL/D/25-05 and EL/D/25-06.\n"
        "The charges in this document are the maximum fees that Distribution and "
        "Supply Licensees may charge customers for the specified services during "
        "the stated period. The Commission approved them after scrutinizing the "
        "Licensees' filings against the approved methodology. They apply only to "
        "commonly required services. For other services, use the rates in CEB's "
        "Standard Construction Costs - 2025. A consumer may dispute a case-by-case "
        "estimate, which may then be revised by the Commission. Approval of the "
        "rates in Standard Construction Costs - 2025 does not approve CEB's internal "
        "guidelines, procedures, or other provisions in that document.\n"
        "If a Licensee uses assets already installed for other service connections, "
        "their costs are not included in the final charge for a new service "
        "connection unless the Licensee has implemented the 'Reimbursement of "
        "Charges Recovered from a Customer' mechanism under section 7.3 of the "
        "approved Methodology for Charges.\n"
        "Abbreviations: A - Ampere; AAC - All Aluminum Conductor; kV - Kilo Volt; "
        "ABC - Arial Bundled Conductor; kVA - Kilovolt Ampere; sq mm - Square "
        "Millimeter; LV - Low Voltage; MV - Medium Voltage; LT - Low Tension."
    ),
    _chunk(
        "RETAIL_OVERHEAD_SINGLE_PHASE", "A", "30A single-phase overhead retail connection", 1, 2,
        "(A) Allowed Charges for Retail Service Connections - Charge Structure.\n"
        "For a 30A single-phase overhead retail service connection, the common "
        "(flat) charge applies up to 50 m from the metering point to the land "
        "boundary. The consumer pays the listed cost for the service connection "
        "beyond 50 m up to the boundary. This is an overhead service connection "
        "below 42 kVA from the low-voltage distribution network.\n"
        "Table 1 - 30A single-phase overhead service connection: fixed cost Rs. "
        "37,500; variable cost for length beyond 50 m and up to 110 m, Rs. 1,670 "
        "per metre; variable cost for length beyond 110 m, Rs. 3,404 per metre.\n"
        "CEB shall bear the cost of developing the LV/MV network beyond the land "
        "boundary for the service connection up to Rs. 400,000 per customer. This "
        "limit does not apply to rectifying overload conditions in the existing "
        "network when providing new service connections."
    ),
    _chunk(
        "RETAIL_OVERHEAD_THREE_PHASE", "A", "Three-phase overhead retail connections and conversions", 1, 2,
        "(A) Allowed Charges for Retail Service Connections\n"
        "For 30A and 60A three-phase overhead retail connections, the common (flat) "
        "charge applies up to 50 m from the metering point to the land boundary. "
        "The consumer pays the listed cost for service connection length beyond 50 m "
        "up to the boundary.\n"
        "Table 2 - Common charge and variable charge per metre: 30A three-phase "
        "retail, Rs. 76,100 and Rs. 4,105/m; 60A three-phase retail, Rs. 85,500 and "
        "Rs. 4,105/m; conversion from 30A single phase to 30A three phase, Rs. "
        "70,500 and Rs. 2,073/m; conversion from 30A single phase to 60A three "
        "phase, Rs. 79,000 and Rs. 2,073/m; conversion from 30A three phase to 60A "
        "three phase, Rs. 58,000 and Rs. 2,073/m.\n"
        "Notes:\n"
        "(1) Common and variable charges indicated above shall be used irrespective "
        "of the number of service poles or quantities of other standard materials "
        "required.\n"
        "(2) Special technical requirements are applicable for service connections "
        "to loads creating disturbances such as welding plants, metal crushers, "
        "interlock brick making machines, and sawmills etc. which cause disturbances "
        "to other customers connected to the same feeder. Technical requirements and "
        "Charges for such service connections shall be determined as per ‘Standard "
        "Construction Cost - 2025’, specifying relevant provision(s) of the manual.\n"
        "CEB shall bear the cost of developing the LV/MV network beyond the boundary "
        "of the land for providing the service connection to the customer up to a "
        "limit of Rs. 400,000 per customer. However, this limit shall not apply for "
        "rectifying overload conditions in the existing network, when providing new "
        "service connections."
    ),
    _chunk(
        "RETAIL_UNDERGROUND", "A", "Underground retail connections and loop services", 2, 2,
        "(2.0) Underground service connections below 42 kVA from the existing low-"
        "voltage distribution network. Fixed charges cover up to 5 m; the variable "
        "charge applies to each metre beyond 5 m.\n"
        "15A/30A single phase: fixed Rs. 155,500; Rs. 7,750 per metre beyond 5 m.\n"
        "30A three phase: fixed Rs. 221,700; Rs. 8,450 per metre beyond 5 m.\n"
        "60A three phase: fixed Rs. 256,500; Rs. 9,800 per metre beyond 5 m.\n"
        "Loop service fixed charges cover up to 2 m; the variable charge applies to "
        "each metre beyond 2 m. 15A/30A single-phase loop: fixed Rs. 14,600; Rs. "
        "300/m. 15A/30A three-phase loop: fixed Rs. 43,600; Rs. 600/m. 60A "
        "three-phase loop: fixed Rs. 44,500; Rs. 710/m.\n"
        "Notes:\n"
        "(1) Fixed and variable charges indicated above shall be used irrespective "
        "quantities of standard materials required.\n"
        "(2) The above charges exclude road reinstatement charges related to the "
        "development.\n"
        "(3) Loop connections shall only be provided for the premises which are in a "
        "same building/structure."
    ),
    _chunk(
        "BULK_OVERHEAD_70_95", "B", "Overhead bulk connections above 42 kVA up to 99 kVA", 3, 3,
        "(B) Allowed Charges for Bulk Supply Connections\n"
        "(1) Bulk Supply Connections from overhead network\n"
        "(1.a) Bulk Supply Connections above 42kVA up to 99kVA and Conversion of "
        "existing connections of capacities lower than 42 kVA\n"
        "Capacity 70kVA. Capacity Cost (Rs.) 1,674,510.\n"
        "Capacity 95kVA. Capacity Cost (Rs.) 3,118,760.\n"
        "i) This cost is inclusive of metering equipment, LV fuse, tail wire and MCCB.\n"
        "ii) The cost of substation shall be borne by CEB.\n"
        "iii) Cost of LV line to be charged for connections beyond 50m off the "
        "existing line at the given rates.\n"
        "iv) However, the total low voltage line lengths should be less than 200m "
        "for 70 kVA connections and 100m for 95 kVA connections from the substation.\n"
        "v) If the customer premises is beyond the specified length here, a new "
        "substation along with a Medium Voltage line should be constructed.\n"
        "a. The cost of substation shall be borne by CEB.\n"
        "b. CEB shall also bear 50% of the cost of new MV line from existing MV "
        "network up to the consumer premises.\n"
        "c. The remaining 50% of the MV line cost will be charged from the customer "
        "at the variable cost for MV lines.\n"
        "d. The full cost of the MV line beyond the boundary of the premises (If "
        "applicable) shall be paid by the consumer.\n"
        "vi) When a non-typical capacity within the limit (as an example 50kVA, which "
        "is below 70kVA) is subjected, the capacity cost shall be calculated by "
        "pro-rating the upper limit capacity cost based on the kVA requirement. "
        "(Example - Rs. 1,674,510*50/70 for 50 kVA)"
    ),
    _chunk(
        "BULK_OVERHEAD_100_1000", "B", "Overhead bulk connections from 100 to 1000 kVA", 3, 4,
        "(1.b) Bulk Supply Connections from Overhead Network (100kVA to 1000kVA)\n"
        "11kV: Fixed Cost (Rs.) 2,000,510; Variable Cost per kVA (Rs.) 8,590.\n"
        "33kV: Fixed Cost (Rs.) 2,322,480; Variable Cost per kVA (Rs.) 8,800.\n"
        "Notes:\n"
        "I. The above charges are for outdoor type substation constructions.\n"
        "II. The above charge is inclusive of following items too.\n"
        "a. Current Transformers\n"
        "b. MCCB & Bus Bar Chamber\n"
        "c. Crimp type Sockets (at the Transformer LV Terminal and MCCBs)\n"
        "d. PVC insulated Cu Cables (Up to 10m from Transformer LV terminals to the MCCB)\n"
        "e. Bulk supply meter box\n"
        "f. 4 Nos. of concrete earthing system with 50 mm2 Cables (30m) with "
        "compression lugs, Earth rods and exothermic materials\n"
        "g. Tap-off from the existing MV line including DDLO, SA, etc.\n"
        "h. RC/PS poles required for the substation\n"
        "III. If a new MV line has to be constructed for bulk supply connection, 50% "
        "of the MV line construction cost up to the customer boundary shall be charged "
        "by the consumer and the balance will be borne by CEB under system augmentation "
        "funds. If any MV line length has to be constructed within the customer "
        "premises, the total cost of that line length shall be charged from the customer.\n"
        "IV. For connections above 1000kVA capacity, charges will be estimated on "
        "case-by-case basis in accordance with CEB Standard Construction Cost - 2025."
    ),
    _chunk(
        "BULK_UNDERGROUND", "B", "Underground bulk supply connections", 4, 4,
        "(2) Bulk Supply Connections from Underground Network.\n"
        "For a 70 kVA three-phase connection, the common charge is Rs. 3,866,000 "
        "with remote monitoring enabled or Rs. 3,577,250 without it; variable "
        "charge: N/A.\n"
        "For a 112 kVA three-phase connection, the common charge is Rs. 5,233,000 "
        "with remote monitoring enabled or Rs. 4,771,000 without it; variable "
        "charge: N/A.\n"
        "For connections from 113 kVA up to 1000 kVA, the common charge is Rs. "
        "4,709,008 with remote monitoring enabled or Rs. 3,059,008 without it; "
        "variable charge: Rs. 21,488/kVA.\n"
        "Notes:\n"
        "I. Above charges for connections with capacities from 70kVA up to 112kVA, "
        "includes installation cost up to the bulk supply meter point from UG LV network.\n"
        "II. Above charge for connection from feeder Pillar (70kVA and 112kVA) includes "
        "the cost of LV cable from feeder pillar, MCCB, bulk supply meter enclosure, "
        "current transformers and energy meter.\n"
        "III. When a non-typical capacity within the limit (70kVA and 112kVA) is "
        "subjected, the capacity cost shall be calculated by pro-rating the upper "
        "limit capacity cost based on the kVA requirement.\n"
        "IV. Above charges for connections with capacities from 113kVA up to 1000kVA, "
        "includes the cost of installation up to the main bus bar chamber.\n"
        "V. Cost estimate for connections from ring or radial substations (1 MVA up "
        "to 16MVA) includes the cost of ring cables from the 11kV underground cable "
        "network to the substation including two ring panels, bus section panels, "
        "earthing system and the radial cables and panels. Relevant charges shall be "
        "estimated using the parameter values given in the CEB Standard Construction "
        "Cost - 2025 manual.\n"
        "VI. The above charges exclude road reinstatement charges related to the development."
    ),
    _chunk(
        "OVERHEAD_LINE_RATES", "C", "LV and MV overhead line construction rates", 4, 4,
        "(C) Allowed charges for Low Voltage (230/400 V) and MV (11kV and 33kV) "
        "Overhead Lines\n"
        "The following charges / rates shall apply for standard overhead line "
        "constructions which are applicable for preparation of case-by-case estimates.\n"
        "Type of Line: LV, Three Phase, ABC 3x70+54.6 sq mm conductor. Charge "
        "(Rs/km): 4,104,700.\n"
        "Type of Line: LV, Three Phase, ABC 3x95+70 sq mm conductor. Charge "
        "(Rs/km): 4,381,200.\n"
        "Type of Line: LV, Three Phase, ABC 3x70+54.6+16 sq mm conductor (for real "
        "estate development). Charge (Rs/km): 4,710,500.\n"
        "Type of Line: 11 kV, Three Phase, Racoon (7/4.09mm) Conductor. Charge "
        "(Rs/km): 7,477,500.\n"
        "Type of Line: 33 kV, Three Phase, Racoon (7/4.09mm) Conductor. Charge "
        "(Rs/km): 8,039,100.\n"
        "Notes:\n"
        "I. For other types of lines (not indicated above) rates provided in CEB "
        "Standard Construction Cost - 2025 shall apply.\n"
        "II. Type of the line required shall be determined based on technical requirements."
    ),
    _chunk(
        "MISC_ROUTINE_SERVICES", "D", "Miscellaneous services: items 1-12", 5, 5,
        "(D) ALLOWED CHARGES FOR MISCELANIOUS SERVICES\n"
        "The charge for disconnection at the customer's request is Rs. 4,400. "
        "Reconnection at the customer's request is Rs. 4,400; reconnection after a "
        "statutory disconnection is Rs. 800.\n"
        "Meter testing charges: an energy meter (230 V), Rs. 5,750; a three-phase "
        "energy meter (less than 42 kV), Rs. 9,000; an energy or energy/demand meter "
        "and associated equipment used at 400 V, Rs. 23,600; the same equipment at "
        "voltages higher than 400 V, Rs. 23,600.\n"
        "Installation testing is CCE*. Changing an account name and/or tariff "
        "category is free of charge. Changing a defective energy or energy/demand "
        "meter is free of charge; for other cases CCE* applies. Provision of temporary "
        "electricity supply and augmentation of an existing electricity supply are CCE*."
    ),
    _chunk(
        "MISC_ESTIMATES_CLEARANCES", "D", "Miscellaneous services: items 13-19", 5, 5,
        "(D) ALLOWED CHARGES FOR MISCELANIOUS SERVICES\n"
        "Issuing an estimate to shift poles, lines, a transformer, or other electrical "
        "plant costs Rs. 5,000; this amount is deductible from the estimate. The "
        "shifting work itself is CCE*.\n"
        "Clearing way leaves is CCE*. If applicable, compensation determined by the "
        "Divisional Secretary is charged for construction at the customer's request.\n"
        "A safety clearance report for building constructions costs Rs. 5,000.00. A "
        "capacity clearance report for bulk supply or indoor transformer installation "
        "costs Rs. 25,000 up to 1 MVA and Rs. 35,000 above 1 MVA; this amount is "
        "deductible from the estimate within its validity period.\n"
        "A duplicate bill is free of charge. Grid interconnection of a generation "
        "facility, other than rooftop solar facilities, is CCE*."
    ),
    _chunk(
        "SOLAR_CONNECTIONS", "D", "Miscellaneous service: item 20, Net Metering/Net Accounting/Net Plus", 6, 6,
        "No 20. Connection charges for Net Metering/Net Accounting/Net Plus schemes\n"
        "The clearance processing charge is Rs. 8,300 for capacity up to and "
        "including 42 kVA and Rs. 22,900 for capacity above 42 kVA.\n"
        "For single-phase Net Metering/Net Accounting connections, excluding harmonic "
        "testing, the charge is Rs. 21,000 when a new meter is required or Rs. 7,500 "
        "when an existing meter is used.\n"
        "For three-phase Net Metering/Net Accounting connections up to and including "
        "42 kVA, excluding harmonic testing, the charge is Rs. 33,500 with a new "
        "meter or Rs. 15,200 with an existing meter. Net Metering/Net Accounting "
        "connections above 42 kVA and Net Plus connections are CCE*.\n"
        "Harmonic testing costs Rs. 10,800 for single phase and Rs. 13,300 for three phase.\n"
        "In the cases where the existing Net Metering/Net Accounting/Net Plus, "
        "agreement expires and re-connection is done under a new agreement, this is "
        "considered as a new connection of Net Metering/Net Accounting/Net Plus, "
        "scheme and may be charged with the above charges. For these cases, if the "
        "existing meter is usable, meter cost shall be excluded.\n"
        "Following options may be employed by CEB in cases where network augmentation "
        "is required for solar absorption\n"
        "In addition to the connection charges above, a Commission approved "
        "capacity-based (per kWp) charge is only applicable for situations where the "
        "network constraints wouldn't allow connection unless a network augmentation "
        "is carried out. Properly documented criteria and proofs should be provided "
        "(on request) in these instances to prove the network constraints.\n"
        "The solar rooftop connection applicant also has the option of fully paying "
        "for the required overall network augmentation, if it is perceived that the "
        "approved capacity-based charge alone would delay the connection of the "
        "subjected prosumer. In such scenarios, the Licensee is required to enter "
        "into an agreement with the consumer to reimburse the capacity-based charges "
        "collected from new prosumer connections made possible due to the augmentation. "
        "This reimbursement is limited to the additional payment made by the consumer, "
        "above the actual capacity-based charge applicable for his/her connection capacity."
    ),
    _chunk(
        "NET_PLUS_PLUS", "D", "Miscellaneous service: item 20.1, Net Plus Plus connections", 6, 6,
        "No 20.1 - Net Plus Plus connections. The clearance processing charge is "
        "Rs. 8,300 for capacity up to and including 42 kVA and Rs. 22,900 for "
        "capacity above 42 kVA. The connection charge is CCE*.\n"
        "Network development charges may be applicable for these connections on a "
        "case-by-case basis and an indicative figure on this cost shall be provided "
        "with the clearance certificate."
    ),
    _chunk(
        "SURCHARGES", "D", "Miscellaneous services: items 21-22, delay payment surcharge", 7, 7,
        "No 21. Delay Payment Surcharge - Bulk Supply Customers\n"
        "15 days after issuing the bill, an annual surcharge rate of 12.09%* shall "
        "be applicable on the outstanding balance. The daily compounding rate shall "
        "be calculated using, (1.1209^(1/365) - 1) and be charged to the bill from "
        "the 16th day onwards. Charges should be calculated using daily compounding "
        "rate for the applicable number of days.\n"
        "No 22. Delay Payment Surcharge - Ordinary Supply Customers\n"
        "30 days after issuing the bill, an annual surcharge rate of 12.09% shall "
        "be applicable on the outstanding balance. The daily compounding rate shall "
        "be calculated using, (1.1209^(1/365) - 1) and be charged to the bill from "
        "the 31st day onwards. Charges should be calculated using daily compounding "
        "rate for the applicable number of days."
    ),
    _chunk(
        "TARIFF_AND_APPLICATION", "D", "Miscellaneous services: items 23-25, tariff and application charges", 7, 7,
        "Changing an ordinary supply customer to the time-of-day tariff has a one-"
        "time meter reprogramming charge of Rs. 18,000 for a single-phase connection "
        "and Rs. 21,300 for a three-phase connection. Based on availability, the "
        "existing single-rate meter shall be replaced with a programmable 3-phase "
        "3-wire meter or a direct-connected single-phase meter free of charge.\n"
        "Converting a time-of-use account to an ordinary supply account is free of charge.\n"
        "The bulk supply connection application fee is Rs. 7,500. It will be set off "
        "from the estimate if payment is made within the price validity period."
    ),
    _chunk(
        "POWER_QUALITY_INVESTIGATION", "D", "Miscellaneous service: item 26, power quality investigation", 7, 7,
        "No 26. Professional fee of independent professional who conduct investigations "
        "for the purposes of individual power quality assessment under section 36(a) "
        "of Electricity (Distribution) Performance Standard Regulations\n"
        "For Single Phase = Rs. 20,000\n"
        "For Three Phase = Rs. 25,000\n"
        "As per the provisions stated in regulation 36 (b) of the Electricity "
        "(Distribution) Performance Standards Regulations;\n"
        "The affected customer shall pay a deposit to the Distribution Licensee in "
        "accordance with the allowed charges, to obtain the services of an independent "
        "professional.\n"
        "If the investigation reveals that the damage to appliances, equipment or "
        "property is caused by abnormal voltages or phase reversals of the Distribution "
        "Licensee's electricity supply, the deposit shall be refunded; and,\n"
        "Where the investigation indicates otherwise, the deposit shall be used for "
        "the payment of professional fees."
    ),
    _chunk(
        "FOOTNOTES_AND_VALIDITY", "Schedule terms", "CCE definition, rate footnote, validity, and estimate breakdown", 7, 7,
        "*CCE - Case by Case Estimate by the Licensee based on Standard Construction "
        "Cost - 2025 and Price List of Materials - 2025 issued by CEB\n"
        "* 12.09% is the Average Weighted Lending Rate published by Central Bank of "
        "Sri Lanka on 31st October 2024\n"
        "These charges are effective for the period starting from 17th March 2025, "
        "until the next revision.\n"
        "Either at the time of submitting an application for a service or within the "
        "period of validity of an estimate issued by a Licensee for a service, if a "
        "customer makes a request in writing, the Licensee shall, within seven (7) "
        "days of such request, provide such customer with a detailed break-up of the "
        "estimate prepared."
    ),
]