import polars as pl
import os

class ParquetLoader:
    """
    Handles writing the MEDS event stream to disk in partitioned Parquet format.
    """
    def __init__(self, output_dir: str):
        self.output_dir = output_dir

    def write_meds_data(self, df: pl.DataFrame):
        """
        Writes the event stream to standard Parquet, partitioned by subject_id
        to simulate Phase 2 production requirements.
        """
        data_path = os.path.join(self.output_dir, "data")
        os.makedirs(data_path, exist_ok=True)
        
        # Write dataset using PyArrow dataset partitioning
        df.write_parquet(
            data_path,
            use_pyarrow=True,
            pyarrow_options={"partition_cols": ["subject_id"]}
        )
        print(f"✅ Successfully wrote MEDS event stream to {data_path}")
