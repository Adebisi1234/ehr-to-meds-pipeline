import polars as pl
from typing import List

class MEDSTransformer:
    """
    Transforms relational EHR DataFrames into the MEDS v0.3 standard event stream.
    """
    
    MEDS_SCHEMA = {
        "subject_id": pl.Int64,
        "time": pl.Datetime("us"),
        "code": pl.Utf8,
        "numeric_value": pl.Float32,
        "text_value": pl.Utf8
    }

    @staticmethod
    def _enforce_schema(df: pl.DataFrame) -> pl.DataFrame:
        """Ensures the output strictly matches the MEDS specification."""
        return df.select([
            pl.col("subject_id").cast(pl.Int64),
            pl.col("time").cast(pl.Datetime("us")),
            pl.col("code").cast(pl.Utf8),
            pl.col("numeric_value").cast(pl.Float32),
            pl.col("text_value").cast(pl.Utf8)
        ])

    def transform_demographics(self, df: pl.DataFrame) -> pl.DataFrame:
        """Melts wide demographics into static MEDS events (null time)."""
        melted = df.melt(
            id_vars=["PATIENT_ID"], 
            value_vars=["GENDER", "RACE"],
            variable_name="concept", 
            value_name="value"
        ).drop_nulls(subset=["value"])

        # Format: DEMOGRAPHICS//[CONCEPT]/[VALUE]
        return melted.select(
            pl.col("PATIENT_ID").alias("subject_id"),
            pl.lit(None).alias("time"),
            pl.format("DEMOGRAPHICS//{}/{}", pl.col("concept"), pl.col("value")).alias("code"),
            pl.lit(None).alias("numeric_value"),
            pl.lit(None).alias("text_value")
        ).pipe(self._enforce_schema)

    def transform_labs(self, df: pl.DataFrame) -> pl.DataFrame:
        """Transforms lab results into MEDS events."""
        return df.select(
            pl.col("PATIENT_ID").alias("subject_id"),
            pl.col("RESULT_TIME").alias("time"),
            pl.format("LOINC/{}", pl.col("LOINC_CODE")).alias("code"),
            pl.col("NUMERIC_RESULT").alias("numeric_value"),
            pl.col("QUALITATIVE_RESULT").alias("text_value")
        ).pipe(self._enforce_schema)

    def build_event_stream(self, raw_tables: dict[str, pl.DataFrame]) -> pl.DataFrame:
        """Orchestrates the transformation and unions all events."""
        events: List[pl.DataFrame] = []
        
        if "demographics" in raw_tables:
            events.append(self.transform_demographics(raw_tables["demographics"]))
            
        if "labs" in raw_tables:
            events.append(self.transform_labs(raw_tables["labs"]))
            
        # Union all event streams into a single MEDS compliant table
        return pl.concat(events, how="vertical").sort(["subject_id", "time"])