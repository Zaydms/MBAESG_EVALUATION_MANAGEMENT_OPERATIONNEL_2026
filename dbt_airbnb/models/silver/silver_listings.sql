SELECT
    CAST(id AS INTEGER) AS listing_id,
    listing_url,
    TRIM(name) AS listing_name,
    TRIM(room_type) AS room_type,
    CAST(minimum_nights AS INTEGER) AS minimum_nights,
    CAST(host_id AS INTEGER) AS host_id,
    CAST(NULLIF(REPLACE(REPLACE(price, '$', ''), ',', ''), '') AS DOUBLE) AS price,
    CAST(created_at AS TIMESTAMP) AS listing_created_at,
    CAST(updated_at AS TIMESTAMP) AS listing_updated_at
FROM {{ ref('bronze_listings') }}