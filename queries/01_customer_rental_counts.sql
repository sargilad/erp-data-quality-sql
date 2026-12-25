-- Exercise 1: rentals per customer
select c.customer_id, c.last_name, c.first_name, count(r.rental_id) as rental_count
from customer AS c
         left join rental AS r
                   on c.customer_id = r.customer_id
group by c.customer_id
order by rental_count desc
--
-- Return EVERY customer with the number of rentals they made, highest first.
-- Columns: customer_id, first_name, last_name, rental_count
--
-- Hint: some customers never rented anything. They must still appear, with 0.
--
-- Write your query below this line, then run: pytest -k rental_counts
