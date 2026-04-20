# MEDS Mapping Strategy

This document outlines the standard mappings from the source EHR to the MEDS schema.

### Demographics
* Extracted from the primary Patient table.
* **MEDS `time`**: Cast to `null` as these are static events.
* **MEDS `code`**: Prefixed using `DEMOGRAPHICS//[VARIABLE]/[VALUE]`. Example: `DEMOGRAPHICS//GENDER/M`.

### Laboratory Results
* **MEDS `time`**: Mapped from the specimen collection/result timestamp.
* **MEDS `code`**: Prioritizes standard LOINC vocabularies (`LOINC/2160-0`). 
* **Values**: Quantitative labs map to `numeric_value` (Float32). Qualitative labs (e.g., "POSITIVE") map to `text_value` (Utf8).
