You should partition by columns that are commonly filtered, and cluster by columns that are commonly ordered, so option 1. Use the following query to create the partitioned table:

CREATE TABLE `kastra-sandbox-501007.DTC_data_warehouse.yellow_taxi_trips_native_partitioned`
PARTITION BY DATE(tpep_dropoff_datetime)
CLUSTER BY VendorID
AS
SELECT *
FROM `kastra-sandbox-501007.DTC_data_warehouse.yellow_taxi_trips_native`