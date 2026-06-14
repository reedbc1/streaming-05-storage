"""This module views the db file created when the producer and consumer are run.

It connects to the database, queries using SQL, shows resulting tables, and then closes
the connection.

"""

from pathlib import Path
from typing import Final

import duckdb

ROOT_DIR: Final[Path] = Path.cwd()
DATA_DIR: Final[Path] = ROOT_DIR / "data"
OUTPUT_DIR: Final[Path] = DATA_DIR / "output"
OUTPUT_DB: Final[Path] = OUTPUT_DIR / "sales.duckdb"


def create_connection():
    """Create connection to database."""
    return duckdb.connect(OUTPUT_DB)


def show_tables(con):
    """Show names of tables and show rows in each table."""
    con.sql("SHOW TABLES").show()
    con.sql("SELECT * FROM consumed_rejected_sales").show()
    con.sql("SELECT * FROM consumed_valid_sales").show()


def analytics(con):
    """Perform SQL queries for analytics on consumed_valid_sales table."""
    # show count by region_id, currency_code, and payment_method
    columns = ["region_id", "currency_code", "payment_method"]
    for column in columns:
        con.sql(
            f"""
            SELECT {column}, COUNT(*) AS count
            FROM consumed_valid_sales
            GROUP BY {column}
            ORDER BY count DESC;
            """
        ).show()


def main():
    """Putting it all together."""
    con = create_connection()
    show_tables(con)
    analytics(con)
    con.close()


if __name__ == "__main__":
    main()
