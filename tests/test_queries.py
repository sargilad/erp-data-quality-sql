"""One test per query file in queries/. A test is skipped until you write its query."""


def test_01_customer_rental_counts(query):
    rows = query("01_customer_rental_counts")

    assert len(rows) == 22, "every customer must appear, including those with no rentals"
    assert set(rows[0].keys()) == {"customer_id", "first_name", "last_name", "rental_count"}

    counts = [row["rental_count"] for row in rows]
    assert sum(counts) == 260, "the counts must add up to all rentals"
    assert counts == sorted(counts, reverse=True), "highest count first"
    assert counts.count(0) == 2, "two customers never rented anything"


def test_02_rentals_without_payment(query, db):
    rows = query("02_rentals_without_payment")

    assert set(rows[0].keys()) == {"rental_id", "customer_id", "rental_date", "return_date"}
    assert len(rows) == 14

    ids = [row["rental_id"] for row in rows]
    assert ids == sorted(ids), "order by rental_id"
    for rental_id in ids:
        paid = db.execute("SELECT COUNT(*) FROM payment WHERE rental_id = ?", (rental_id,)).fetchone()[0]
        assert paid == 0, f"rental {rental_id} does have a payment"


def test_03_revenue_by_store(query, db):
    rows = query("03_revenue_by_store")

    assert set(rows[0].keys()) == {"store_id", "city", "payment_count", "total_revenue"}
    assert len(rows) == 2, "one row per store"

    revenues = [row["total_revenue"] for row in rows]
    assert revenues == sorted(revenues, reverse=True), "highest revenue first"

    # Reconciliation: the stores together must account for every payment.
    total_paid = db.execute("SELECT ROUND(SUM(amount), 2), COUNT(*) FROM payment").fetchone()
    assert round(sum(revenues), 2) == total_paid[0], "store totals must add up to all payments"
    assert sum(row["payment_count"] for row in rows) == total_paid[1]


def test_04_films_never_rented(query):
    rows = query("04_films_never_rented")

    assert set(rows[0].keys()) == {"film_id", "title", "copies"}
    assert [row["film_id"] for row in rows] == [4, 9, 15, 23, 28], "5 films, ordered by film_id"

    copies = {row["film_id"]: row["copies"] for row in rows}
    assert copies[9] == 0, "films with no inventory must show 0 copies"
    assert copies[4] == 1, "films with copies that were never rented must also appear"
