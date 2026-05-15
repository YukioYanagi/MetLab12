WITH closed_deals AS (
    SELECT
        c.id AS client_id,
        c.company_name,
        COUNT(d.id) AS won_deals_count,
        COALESCE(SUM(d.amount), 0) AS closed_revenue
    FROM clients c
    JOIN deals d ON d.client_id = c.id
    WHERE d.status = 'WON'
      AND d.expected_close_date BETWEEN :date_from AND :date_to
    GROUP BY c.id, c.company_name
),
overdue_tasks AS (
    SELECT
        client_id,
        COUNT(id) AS overdue_tasks_count
    FROM tasks
    WHERE status = 'OVERDUE'
    GROUP BY client_id
)
SELECT
    cd.company_name,
    cd.won_deals_count,
    cd.closed_revenue,
    COALESCE(ot.overdue_tasks_count, 0) AS overdue_tasks_count
FROM closed_deals cd
LEFT JOIN overdue_tasks ot ON ot.client_id = cd.client_id
ORDER BY cd.closed_revenue DESC, cd.won_deals_count DESC
LIMIT 10;

