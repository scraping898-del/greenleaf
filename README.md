# greenleaf

Greenleaf Food Pantry in Madison keeps its inventory in a small Postgres database, and every change to the database is a numbered SQL file in `migrations/`: 001, 002, 003 and so on, applied in order.

Last month two volunteers each added a file called `003_...` on the same afternoon, and a third edited `002_add_stock.sql` after it had already run on the live database. Staging and production ended up with different tables, and the Saturday intake screen failed for two hours. From now on every pull request has its migrations run against a real, empty Postgres database before it can merge: numbers must be unique and in order, a file that has already been applied on main must not be edited, and running the whole set a second time must change nothing.
