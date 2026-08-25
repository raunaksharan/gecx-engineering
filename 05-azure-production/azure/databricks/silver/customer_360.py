from pyspark.sql import functions as F

transactions = spark.table("bronze.transactions")

# The AI service should not repeatedly inspect raw transactions. Customer 360
# turns event-level data into a governed, reusable analytical contract.
customer_360 = (
    transactions.groupBy("customer_id")
    .agg(
        F.sum("amount").alias("total_transaction_amount"),
        F.avg("amount").alias("average_transaction_amount"),
        F.count("*").alias("transaction_count"),
        F.max("_ingested_at").alias("last_transaction_ingested_at"),
    )
)

customer_360.write.format("delta").mode("overwrite").saveAsTable(
    "silver.customer_360"
)
