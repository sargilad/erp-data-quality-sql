-- Exercise 3: revenue per store (joining 4 tables)
select s.store_id, s.city, count(*) as payment_count, ROUND(SUM(p.amount), 2) as total_revenue
from payment as p
         join rental as r on p.rental_id = r.rental_id
         join inventory as i on r.inventory_id = i.inventory_id
         join store as s on i.store_id = s.store_id
group by s.store_id, s.city
order by total_revenue desc

--
-- In an ERP this is "sales by branch". A payment has no store_id,
-- so follow the chain: payment -> rental -> inventory -> store.
-- Columns: store_id, city, payment_count, total_revenue
-- total_revenue rounded to 2 decimals (hint: ROUND(SUM(...), 2)).
-- Highest revenue first.
--
-- Write your query below this line, then run: pytest -k revenue_by_store
