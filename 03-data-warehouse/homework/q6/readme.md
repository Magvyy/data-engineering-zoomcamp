The estimated process size for the partitioned table is 26.84MB and for the unpartitioned table it's 310.24MB, so option 2.

SELECT DISTINCT(VendorID)
FROM `kastra-sandbox-501007.DTC_data_warehouse.yellow_taxi_trips_native(_partitioned)`
WHERE tpep_dropoff_datetime BETween "2024-03-01" AND "2024-03-15"