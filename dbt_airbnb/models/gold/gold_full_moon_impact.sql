WITH reviews_with_moon AS (
    SELECT
        CASE
            WHEN f.full_moon_date IS NOT NULL THEN TRUE
            ELSE FALSE
        END AS is_full_moon_night,
        r.sentiment
    FROM {{ ref('silver_reviews') }} r
    LEFT JOIN {{ ref('silver_full_moon_dates') }} f
        ON r.review_date = f.full_moon_date
),

sentiment_counts AS (
    SELECT
        is_full_moon_night,
        sentiment,
        COUNT(*) AS reviews_count
    FROM reviews_with_moon
    GROUP BY
        is_full_moon_night,
        sentiment
),

totals AS (
    SELECT
        is_full_moon_night,
        SUM(reviews_count) AS total_reviews
    FROM sentiment_counts
    GROUP BY is_full_moon_night
)

SELECT
    sc.is_full_moon_night,
    sc.sentiment,
    sc.reviews_count,
    t.total_reviews,
    ROUND(sc.reviews_count * 100.0 / t.total_reviews, 2) AS sentiment_percentage
FROM sentiment_counts sc
LEFT JOIN totals t
    ON sc.is_full_moon_night = t.is_full_moon_night