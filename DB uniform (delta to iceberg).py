# Databricks notebook source
# MAGIC %sql
# MAGIC create table cloning.default.uniform (id int, name string) tblproperties 
# MAGIC ('delta.columnMapping.mode'='name',
# MAGIC 'delta.enableIcebergCompatV2'='true',
# MAGIC 'delta.universalFormat.enabledFormats'='iceberg');

# COMMAND ----------

# MAGIC %sql
# MAGIC insert into uniform (id, name) values (1, 'deep');