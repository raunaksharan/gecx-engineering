from pyspark.sql import functions as F

source_path = dbutils.widgets.get("source_path")

# The bronze boundary keeps an immutable-ish copy of source records and adds an
# ingestion timestamp. In a real bank, this is also where schema evolution and
# data-quality quarantine policies would be enforced.
(
    spark.read.format("parquet").load(source_path)
    .withColumn("_ingested_at", F.current_timestamp())
    .write.format("delta").mode("append")
    .saveAsTable("bronze.transactions")
)
