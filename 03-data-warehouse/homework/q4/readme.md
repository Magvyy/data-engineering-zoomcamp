Running the following query:

SELECT COUNT(1) AS `count`
FROM `kastra-sandbox-501007.DTC_data_warehouse.yellow_taxi_trips_native`
WHERE fare_amount = 0

gives 8333 as the count.