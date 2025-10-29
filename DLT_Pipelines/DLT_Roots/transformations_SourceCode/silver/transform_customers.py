import dlt
from pyspark.sql.functions import *
from pyspark.sql.types import *

#Transforming Customer Data
@dlt.view(
    name = "customers_enr_view"
)
def customers_enr_view():
    df = spark.readStream.table("customer_stg")
    df = df.withColumn("customer_name", upper(col("customer_name")))
    return df



#Creating Destination Silver Table

dlt.create_streaming_table(
    name = "customer_enr"
)

dlt.create_auto_cdc_flow(
  target = "customer_enr",
  source = "customers_enr_view",
  keys = ["customer_id"],
  sequence_by = "last_updated",
  apply_as_deletes = None,
  apply_as_truncates = None,
  except_column_list = None,
  stored_as_scd_type = 1
)