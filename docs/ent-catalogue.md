# ENT catalogue: source and coverage policy

This catalogue is **not a complete list of ENT medicines sold in Pakistan**. ENT is a clinical use, not a single regulatory drug class: the same antibiotic or pain medicine may be used in many specialties. Presence in a public index also does not prove that a product or a particular batch is currently available or appropriate for a patient.

For each new Pakistani brand, record the name, active ingredient, strength, dosage form, pack size, manufacturer, registration number, source URL and source date. Preserve the registration number as a string so leading zeroes are not lost. Do not infer these fields from a brand name. Do not add dosing instructions from market listings. Verify product status and safety alerts separately before clinical use.

The two initial nasal-spray records were transcribed from the [DRAP Pharmaceutical Product Price Index](https://e.dra.gov.pk/public/price). They are a limited, source-backed starting batch, not a claim of exhaustive coverage. DRAP's [registered-drug information](https://www.dra.gov.pk/news_updates/regulatory_updates/updated-database-of-pharmaceutical-and-biological-drug-product/) explains the registry fields and its reference-only purpose.

Existing `data/medicines` records largely cite `Clinical DB 2015`; existing `data/brands` records generally lack active-ingredient and registration-number links. They should not be treated as a current, verified market inventory. In particular, do not add Otrivin merely from brand recognition: [DRAP's 4 December 2026 alert](https://www.dra.gov.pk/wp-content/uploads/2026/12/70.-Rapid-Alert-Ortivin-nasal-spray-Euthyrox-tab.pdf) identifies an unregistered sampled batch.

Before claiming complete ENT coverage, obtain an authoritative current product export or a reviewed list of ingredients and products, deduplicate by registration number plus formulation, review ambiguous combinations with a pharmacist/ENT clinician, and reconcile recalls and availability. The clinic's current medicine sync imports only `data/medicines/*.json` and `generic_name`; it does not import these brand records. Updating that sync is a separate integration step.
