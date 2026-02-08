# Databricks notebook source
# MAGIC %sql
# MAGIC -- describe history deep;
# MAGIC -- create table deep_shallow shallow clone deep;
# MAGIC -- insert into deep values(10,'new data');
# MAGIC -- describe detail deep_shallow;
# MAGIC -- select distinct _metadata.file_path from deep_shallow;
# MAGIC select * from deep_shallow;