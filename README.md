# EHR to MEDS Pipeline (Code Sample)

This repository demonstrates a highly optimized, modular Python ETL pipeline designed to transform normalized Electronic Health Record (EHR) data into the [Medical Event Data Standard (MEDS) v0.3](https://github.com/Medical-Event-Data-Standard/meds).

## Architecture Highlights
* **Engine:** Built with `Polars` for highly optimized, memory-efficient vector processing (vastly outperforming standard Pandas for multi-million row clinical datasets).
* **Typing:** Strict PEP-8 compliance and Python type-hinting to ensure robust schema enforcement.
* **Partitioning:** Leverages `PyArrow` for writing sharded Parquet files partitioned by `subject_id` to support Phase 2 scaling (200k+ patients).

## Usage
To execute the mock pipeline locally:
```bash
pip install -r requirements.txt
python src/pipeline.py
