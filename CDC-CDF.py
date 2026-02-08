# Databricks notebook source
# MAGIC %sql
# MAGIC -- create catalog latestcatalog
# MAGIC -- managed location 'abfss://raw@storageacccentralindia.dfs.core.windows.net/latestcatalog';
# MAGIC -- create table latestcatalog.default.orders (id int, name string, cust_id int, status string);
# MAGIC -- create table latestcatalog.default.deep (id int, name string);
# MAGIC -- insert into latestcatalog.default.deep values (1,'deep'),(2,'ghetia'),(3,'abc');
# MAGIC -- alter table latestcatalog.default.deep set tblproperties (enabledChangeDataFeed = true);
# MAGIC update latestcatalog.default.deep set id = 0, name = 'xyz' where id = 3;
# MAGIC -- insert into latestcatalog.default.deep values (7,'ghetia my guy');
# MAGIC -- delete from latestcatalog.default.deep where id = 7;

# COMMAND ----------

# MAGIC %sql
# MAGIC describe history latestcatalog.default.deep;
# MAGIC select * from table_changes('deep', 3);