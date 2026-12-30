-- name: growth
SELECT section, item,
 SUM(CASE WHEN year='FY2024' THEN rm END) fy24, SUM(CASE WHEN year='FY2025' THEN rm END) fy25,
 ROUND(100.0*(SUM(CASE WHEN year='FY2025' THEN rm END)-SUM(CASE WHEN year='FY2024' THEN rm END))/ABS(SUM(CASE WHEN year='FY2024' THEN rm END)),1) change_pct
FROM results GROUP BY section, item;
-- name: margins
SELECT section, year,
 ROUND(100.0*SUM(CASE WHEN item='Gross profit' THEN rm END)/SUM(CASE WHEN item='Turnover' THEN rm END),1) gross_margin,
 ROUND(100.0*SUM(CASE WHEN item='Trading profit' THEN rm END)/SUM(CASE WHEN item='Turnover' THEN rm END),1) trading_margin
FROM results WHERE section IN ('Group','Pick n Pay','Boxer') GROUP BY section, year;
