import os
from extract import SnowflakeExtractor
from transform import MEDSTransformer
from load import ParquetLoader

def run_pipeline():
    print("🚀 Starting EHR to MEDS ETL Pipeline...")
    
    # 1. Extract
    extractor = SnowflakeExtractor()
    target_cohort = [101, 102, 103]
    raw_data = extractor.fetch_cohort_data(target_cohort)
    
    # 2. Transform
    transformer = MEDSTransformer()
    meds_events = transformer.build_event_stream(raw_data)
    
    print("\nSample of Generated MEDS Event Stream:")
    print(meds_events.head())
    
    # 3. Load
    output_dir = os.path.join(os.path.dirname(__file__), "../output")
    loader = ParquetLoader(output_dir)
    loader.write_meds_data(meds_events)
    
    print("🏁 Pipeline execution complete. Ready for validation.")

if __name__ == "__main__":
    run_pipeline()
