# Databricks notebook source
# MAGIC %sql
# MAGIC -- create table cloning.cloning.orders (id int, name string)
# MAGIC -- tblproperties (
# MAGIC --   'delta.autoOptimize.optimizeWrite'='false',
# MAGIC --   'delta.autoOptimize.autoCompact'='false'
# MAGIC -- );
# MAGIC -- select * from orders;
# MAGIC -- describe history orders;
# MAGIC select distinct _metadata.file_path from cloning.cloning.orders;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- insert into orders values (1,'deep');
# MAGIC -- insert into orders values (2,'ghetia');
# MAGIC -- insert into orders values (3,'good');
# MAGIC optimize orders;