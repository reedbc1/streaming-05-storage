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

con = duckdb.connect(OUTPUT_DB)

con.sql("SHOW TABLES").show()

con.sql("SELECT * FROM consumed_rejected_sales").show()

con.sql("SELECT * FROM consumed_valid_sales").show()

con.close()
