SELECT
    l.room_type,
    r.sentiment,
    COUNT(*) AS reviews_count
FROM {{ ref('silver_reviews') }} r
LEFT JOIN {{ ref('silver_listings') }} l
    ON r.listing_id = l.listing_id
GROUP BY
    l.room_type,
    r.sentiment