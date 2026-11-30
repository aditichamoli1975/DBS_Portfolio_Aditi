from pathlib import Path

import duckdb

here = Path(__file__).parent
source = here / "report_history.parquet"
target = here / "report_zstd.parquet"

source_sql = str(source).replace("\\", "/")
target_sql = str(target).replace("\\", "/")

con = duckdb.connect()
con.execute(f"""
    COPY (
        SELECT * FROM read_parquet('{source_sql}')
    )
    TO '{target_sql}'
    (FORMAT parquet, COMPRESSION zstd)
""")

snappy_mb = source.stat().st_size / 1_000_000
zstd_mb = target.stat().st_size / 1_000_000

print(f"Snappy: {snappy_mb:.2f} MB")
print(f"Zstd:   {zstd_mb:.2f} MB")
print(f"Saved:  {snappy_mb - zstd_mb:.2f} MB")
