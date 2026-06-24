Using this query:

SELECT t.tip_amount, z2."Zone"
FROM green_taxi_trips t
JOIN taxi_zones z1
ON t."PULocationID" = z1."LocationID"
JOIN taxi_zones z2
ON t."DOLocationID" = z2."LocationID"
WHERE z1."Zone" = 'East Harlem North'
AND '2025-11-01'::DATE <= t.lpep_dropoff_datetime::DATE
AND t.lpep_dropoff_datetime::DATE < '2025-12-01'::DATE
ORDER BY t.tip_amount DESC
LIMIT 1;

We get that it's yorkville west