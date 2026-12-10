
-- AIRPORT OPERATIONS ANALYSIS

-- Query 1: Total number of flights
SELECT COUNT(*) AS total_flights
FROM flights;

-- Query 2: Total number of airlines
SELECT COUNT(DISTINCT op_unique_carrier) AS total_airlines
FROM flights;

-- Query 3: Top 10 airlines by flight count
SELECT
    op_unique_carrier,
    COUNT(*) AS total_flights
FROM flights
GROUP BY op_unique_carrier
ORDER BY total_flights DESC
LIMIT 10;

-- Query 4: Average departure delay
SELECT AVG(dep_delay) AS average_departure_delay
FROM flights;

-- Query 5: Average arrival delay
SELECT AVG(arr_delay) AS average_arrival_delay
FROM flights;

-- Query 6: Top 10 busiest origin airports
SELECT
    origin,
    COUNT(*) AS total_flights
FROM flights
GROUP BY origin
ORDER BY total_flights DESC
LIMIT 10;
