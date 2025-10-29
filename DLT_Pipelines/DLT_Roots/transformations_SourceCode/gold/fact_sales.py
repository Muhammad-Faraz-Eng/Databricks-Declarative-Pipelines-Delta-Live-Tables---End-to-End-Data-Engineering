import dlt


# Create Empty Streaming Table
dlt.create_streaming_table(
    name = "facts_sales"
)


# Creating AUTO CDC FLOW

dlt.create_auto_cdc_flow(
  target = "facts_sales",
  source = "sales_enr_view",
  keys = ["sales_id"],
  sequence_by = "sale_timestamp",
  apply_as_deletes = None,
  apply_as_truncates = None,
  except_column_list = None,
  column_list=None,
  stored_as_scd_type = 1,
  track_history_column_list = None,
  track_history_except_column_list = None
)