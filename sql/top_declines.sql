SELECT
    decline_code,
    COUNT(*) AS decline_count,
    ROUND(SUM(amount), 2) AS declined_volume_usd,
    ROUND(
        100.0 * COUNT(*) / NULLIF((SELECT COUNT(*) FROM payments WHERE status = 'declined'), 0),
        2
    ) AS share_of_declines_pct
FROM payments
WHERE status = 'declined' AND decline_code IS NOT NULL
GROUP BY decline_code
ORDER BY decline_count DESC;
