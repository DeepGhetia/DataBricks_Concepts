# Databricks notebook source
# MAGIC %sql
# MAGIC -- create table orders (id int, name string);
# MAGIC -- insert into orders values (1,'deep'),(2,'ghetia');
# MAGIC select distinct _metadata.file_path from orders;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- create table deep_clone clone orders;
# MAGIC -- select * from deep_clone;
# MAGIC select distinct _metadata.file_path from deep_clone;