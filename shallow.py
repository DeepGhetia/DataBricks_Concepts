# Databricks notebook source
# MAGIC %sql
# MAGIC -- create table cust (id int, name string);
# MAGIC -- insert into cust values (2,'ghetia'),(3,'adi');
# MAGIC -- delete from cust where id = 2;
# MAGIC -- update cust set id = 10, name='deep ghetia' where id=1;
# MAGIC -- describe history cust;
# MAGIC -- select distinct _metadata.file_path from cust;
# MAGIC -- create table shallow_cust shallow clone cust;
# MAGIC -- describe history shallow_cust;
# MAGIC -- insert into cust values (6,'mohit');
# MAGIC select * from cust;
# MAGIC -- delete from cust;

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from shallow_cust;
# MAGIC -- describe history shallow_cust;
# MAGIC -- insert into shallow_cust values(6,'mohit');
# MAGIC -- delete from shallow_cust where id = 2;
# MAGIC -- select distinct _metadata.file_path from shallow_cust;
# MAGIC -- if the data is referenced by either of the both src or cloned table the data ill not be deleted in any case 