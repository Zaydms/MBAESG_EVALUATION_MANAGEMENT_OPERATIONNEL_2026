SELECT
    h.host_id,
    h.host_name,
    h.is_superhost,
    COUNT(l.listing_id) AS listings_count,
    ROUND(AVG(l.price), 2) AS avg_listing_price
FROM {{ ref('silver_hosts') }} h
LEFT JOIN {{ ref('silver_listings') }} l
    ON h.host_id = l.host_id
GROUP BY
    h.host_id,
    h.host_name,
    h.is_superhost