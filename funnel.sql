-- The loader in check_funnel.py defines the input schema.
-- Use the source row as a final tie-breaker for simultaneous events.
WITH ordered AS (
    SELECT user_id, level, page,
           ROW_NUMBER() OVER event_order AS seq,
           LEAD(level) OVER event_order AS next_level
    FROM events
    WHERE user_id IS NOT NULL AND TRIM(user_id) <> ''
    WINDOW event_order AS (
        PARTITION BY user_id ORDER BY ts, session_id, item_no, src_row
    )
),
per_user AS (
    SELECT user_id,
           MAX(CASE WHEN seq = 1 THEN level END) AS first_level,
           MIN(CASE WHEN level = 'free' THEN seq END) AS first_free,
           MIN(CASE WHEN level = 'free' AND page = 'Upgrade' THEN seq END) AS first_visit,
           MIN(CASE WHEN page = 'Submit Upgrade' THEN seq END) AS first_upgrade,
           SUM(CASE WHEN page = 'Submit Upgrade' THEN 1 ELSE 0 END) AS submissions,
           SUM(CASE WHEN page = 'Submit Upgrade' AND next_level = 'paid'
                    THEN 1 ELSE 0 END) AS paid_next
    FROM ordered GROUP BY user_id
)
SELECT COUNT(*) AS identified_users,
       COUNT(first_free) AS free_users,
       COUNT(CASE WHEN first_level = 'free' THEN 1 END) AS initially_free,
       COUNT(first_visit) AS visitors,
       COUNT(CASE WHEN first_free <= first_upgrade THEN 1 END) AS converted_from_free,
       COUNT(CASE WHEN first_visit < first_upgrade THEN 1 END) AS converted_after_visit,
       COUNT(CASE WHEN first_visit IS NOT NULL AND first_upgrade IS NULL THEN 1 END) AS nonconverters,
       COALESCE(SUM(submissions), 0) AS submissions,
       COALESCE(SUM(paid_next), 0) AS paid_next
FROM per_user;
