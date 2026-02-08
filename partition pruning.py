# Databricks notebook source
from pyspark.sql.types import *
from pyspark.sql.functions import *

# Generate 1 million rows
df = spark.range(1, 1_000_001)

# Add columns
df = df.withColumn(
    "country",
    when(col("id") % 5 == 0, "US")
    .when(col("id") % 5 == 1, "IN")
    .when(col("id") % 5 == 2, "UK")
    .when(col("id") % 5 == 3, "DE")
    .otherwise("FR")
).withColumn(
    "amount", (rand() * 1000).cast("int")
)

df.repartition(5).write.mode('append').format('delta').partitionBy('country').saveAsTable('cloning.cloning.partition')

# COMMAND ----------

# MAGIC %sql
# MAGIC -- select sum(amount) as amt from cloning.cloning.partition where country = 'DE';
# MAGIC describe detail cloning.cloning.partition;