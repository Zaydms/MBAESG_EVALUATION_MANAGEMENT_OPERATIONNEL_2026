SELECT
    CAST(id AS INTEGER) AS host_id,
    TRIM(name) AS host_name,
    CASE
        WHEN is_superhost = 't' THEN TRUE
        WHEN is_superhost = 'f' THEN FALSE
        ELSE NULL
    END AS is_superhost,
    CAST(created_at AS TIMESTAMP) AS host_created_at,
    CAST(updated_at AS TIMESTAMP) AS host_updated_at
FROM {{ ref('bronze_hosts') }}