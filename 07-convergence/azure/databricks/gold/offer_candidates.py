from pyspark.sql import functions as F

features = spark.table("gold.customer_features")

# Candidate generation happens before the LLM call. Hard commercial rules and
# large-scale filtering belong in distributed data processing, not in prompts.
candidates = (
    features.select(
        "customer_id",
        "high_transaction_activity",
        "average_transaction_band",
    )
    .withColumn(
        "candidate_product",
        F.when(F.col("high_transaction_activity"), "premium_card")
         .otherwise("cashback_card"),
    )
)

candidates.write.format("delta").mode("overwrite").saveAsTable(
    "gold.offer_candidates"
)
