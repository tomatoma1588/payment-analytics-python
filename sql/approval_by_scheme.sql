SELECT
    card_scheme,
    COUNT(*) AS total_attempts,
    SUM(CASE WHEN status = 'approved' THEN 1 ELSE 0 END) AS approved_count,
    ROUND(
        100.0 * SUM(CASE WHEN status = 'approved' THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0),
        2
    ) AS approval_rate_pct
FROM payments
GROUP BY card_scheme
ORDER BY approval_rate_pct DESC;
