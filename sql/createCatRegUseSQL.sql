CREATE TABLE cat_reg AS
SELECT
    "Category" AS category,

    SUM(
        CASE WHEN "Region" = 'East'
        THEN "TotalPrice"::NUMERIC
        ELSE 0 END
    ) AS east,

    SUM(
        CASE WHEN "Region" = 'West'
        THEN "TotalPrice"::NUMERIC
        ELSE 0 END
    ) AS west,

    SUM("TotalPrice"::NUMERIC) AS grand_total

FROM food_sales
GROUP BY "Category"
ORDER BY "Category";
