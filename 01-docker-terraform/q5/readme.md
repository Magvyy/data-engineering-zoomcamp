Using this query:

SELECT z."Zone", COUNT(1) AS trip_count
FROM green_taxi_trips t
JOIN taxi_zones z
ON t."PULocationID" = z."LocationID"
WHERE t.lpep_pickup_datetime::DATE = '2025-11-18'::DATE
GROUP BY z."Zone"
ORDER BY trip_count DESC
LIMIT 1;

We get that it's East Harlem North with 434 pickups.