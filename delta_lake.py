# Databricks notebook source
# MAGIC %sql
# MAGIC -- create table raw_zone.default.orders (id int, date timestamp, price int, status string);
# MAGIC -- insert into raw_zone.default.orders values
# MAGIC -- (1,timestamp '2025-01-01 00:00:00',100,'shipped'),
# MAGIC -- (2,timestamp '2025-01-01 00:00:00',200,'closed'),
# MAGIC -- (3,timestamp '2025-01-01 00:00:00',1000,'open'),
# MAGIC -- (4,timestamp '2025-01-01 00:00:00',1750,'cancelled');
# MAGIC -- describe extended raw_zone.default.orders;
# MAGIC create volume raw_zone.default.delta_vol;

# COMMAND ----------

# DBTITLE 1,Dealing with Volumes in DB
dbutils.fs.mkdirs('/Volumes/raw_zone/default/delta_vol/orders_data')

# COMMAND ----------

from pyspark.sql.functions import *
from pyspark.sql.types import *

lt = [(6,"2025-01-03",123,"cancelled"), (7,"2025-01-03",123,"done")]
df = spark.createDataFrame(lt).toDF('id','order_date','cust_id','status')
df = df.withColumn('order_date',to_date(col('order_date')))
df.write.mode('append').format('delta').option('path','/Volumes/raw_zone/default/delta_vol/orders_data').save()

# COMMAND ----------

df = spark.read.format('delta').option('path','/Volumes/raw_zone/default/delta_vol/orders_data').load()
df.show()

# COMMAND ----------

# MAGIC %sql
# MAGIC -- select * from delta.`/Volumes/raw_zone/default/delta_vol/orders_data`;
# MAGIC -- describe extended DELTA.`/Volumes/raw_zone/default/delta_vol/orders_data`;
# MAGIC -- insert into delta.`/Volumes/raw_zone/default/delta_vol/orders_data` values (6,"2025-01-03",123,"cancelled"), (7,"2025-01-03",12,"done");
# MAGIC delete from delta.`/Volumes/raw_zone/default/delta_vol/orders_data` where cust_id = 123;
# MAGIC -- select * from json.`/Volumes/raw_zone/default/delta_vol/orders_data/_delta_log/00000000000000000003.json`