from pyspark.sql import functions as F

customer_360 = spark.table("silver.customer_360")

# Keep features business-readable. This lets downstream teams reason about the
# signals without coupling the data contract to a particular prompt or model.
features = (
    customer_360
    .withColumn(
        "high_transaction_activity",
        F.col("transaction_count") >= F.lit(50),
    )
    .withColumn(
        "average_transaction_band",
        F.when(F.col("average_transaction_amount") >= 1000, "high")
         .when(F.col("average_transaction_amount") >= 250, "medium")
         .otherwise("low"),
    )
)

features.write.format("delta").mode("overwrite").saveAsTable(
    "gold.customer_features"
)
