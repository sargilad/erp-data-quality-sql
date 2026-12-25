-- Exercise 2: rentals without a payment (data-quality check)

SELECT r.rental_id, r.customer_id, r.rental_date, r.return_date
FROM rental AS r
         LEFT JOIN payment AS p
                   ON p.rental_id = r.rental_id
where p.payment_id is null
ORDER BY r.rental_id desc;

--second option:

-- SELECT r.rental_id, r.customer_id, r.rental_date, r.return_date
-- FROM rental AS r
-- where not exists(select 1
--                  from payment as p
--                  where p.rental_id = r.rental_id)
-- order by r.rental_id desc
--
-- In an ERP this is "orders with no invoice or receipt".
-- Return every rental that has NO row in the payment table.
-- Columns: rental_id, customer_id, rental_date, return_date
-- Order by rental_id.
--
-- Hint: LEFT JOIN, then keep only the rows where the payment side is NULL.
-- Bonus: write it a second way with NOT EXISTS, and check that both give the same result.
--
-- Write your query below this line, then run: pytest -k without_payment
