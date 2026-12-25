"""One test per query file in queries/. A test is skipped until you write its query."""


def test_01_customer_rental_counts(query):
    rows = query("01_customer_rental_counts")

    assert len(rows) == 22, "every customer must appear, including those with no rentals"
    assert set(rows[0].keys()) == {"customer_id", "first_name", "last_name", "rental_count"}

    counts = [row["rental_count"] for row in rows]
    assert sum(counts) == 260, "the counts must add up to all rentals"
    assert counts == sorted(counts, reverse=True), "highest count first"
    assert counts.count(0) == 2, "two customers never rented anything"
