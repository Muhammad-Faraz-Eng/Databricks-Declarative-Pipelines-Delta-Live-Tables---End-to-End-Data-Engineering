import dlt

#Creating Empty Streaming Table

#Sales Expectations

sales_rules = {
    "rule_1" : "sales_id IS NOT NULL"
}

dlt.create_streaming_table(
    name = "sales_stg",
    expect_all_or_drop = sales_rules
)


#Creating East Sale Flow
@dlt.append_flow(target="sales_stg")
def east_sales():
  df= spark.readStream.table("dlt_cdc_scd.source.sales_east")
  return df

#Creating West Sale Flow
@dlt.append_flow(target="sales_stg")
def west_sales():
  df=  spark.readStream.table("dlt_cdc_scd.source.sales_west")
  return df
