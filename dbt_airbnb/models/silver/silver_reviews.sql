SELECT
    CAST(listing_id AS INTEGER) AS listing_id,
    CAST(date AS DATE) AS review_date,
    TRIM(reviewer_name) AS reviewer_name,
    TRIM(comments) AS comments,
    COALESCE(NULLIF(LOWER(TRIM(sentiment)), ''), 'unknown') AS sentiment
FROM {{ ref('bronze_reviews') }}