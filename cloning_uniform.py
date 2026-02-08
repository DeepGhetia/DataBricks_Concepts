# Databricks notebook source
# MAGIC %sql
# MAGIC -- create table cust (id int, name string);
# MAGIC -- insert into cust values (1,'deep'),(2,'ghetia');
# MAGIC -- select distinct _metadata.file_path from cust;
# MAGIC -- drop table cust;
# MAGIC -- create table cloning.cloning.shallow_cust shallow clone cust;

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from shallow_cust;
# MAGIC -- insert into shallow_cust values (3,'ghetia');
# MAGIC -- select distinct _metadata.file_path from shallow_cust;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- create table deep (id int, name string) tblproperties (
# MAGIC -- 'delta.columnMapping.mode'='name',
# MAGIC -- 'delta.enableIcebergCompatV2'='true',
# MAGIC -- 'delta.universalFormat.enabledFormats'='iceberg'
# MAGIC -- );
# MAGIC -- show tblproperties deep;
# MAGIC insert into deep values (1,'deep'),(2,'ghetia');

# COMMAND ----------

