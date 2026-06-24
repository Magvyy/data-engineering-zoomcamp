Using the following query:

SELECT lpep_pickup_datetime::DATE
FROM green_taxi_trips
WHERE trip_distance < 100
ORDER BY trip_distance DESC
LIMIT 1;

We get 2025-11-14