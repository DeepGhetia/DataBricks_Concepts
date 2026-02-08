# Databricks notebook source
# MAGIC %skip
# MAGIC %sql
# MAGIC -- drop table orders_ext;
# MAGIC
# MAGIC -- create table for_volumes.default.orders_ext (id int, name string)
# MAGIC -- location 'abfss://volume@storageacccentralindia.dfs.core.windows.net/orders/ext'
# MAGIC
# MAGIC insert into for_volumes.default.orders_ext values
# MAGIC (1,'deep');
# MAGIC insert into for_volumes.default.orders_ext values
# MAGIC (2,'ghetia');
# MAGIC insert into for_volumes.default.orders_ext values
# MAGIC (3,'djg');
# MAGIC
# MAGIC -- update orders_ext set id = 7, name = 'jay' where id = 2;
# MAGIC
# MAGIC -- insert overwrite table orders_ext values (1,'deep');

# COMMAND ----------

# MAGIC %sql
# MAGIC -- select * from orders_ext;
# MAGIC -- vacuum orders_ext retain 0 hours dry run;
# MAGIC -- describe history orders_ext;
# MAGIC OPTIMIZE orders_ext;