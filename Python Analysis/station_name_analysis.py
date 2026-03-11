from pathlib import Path

import polars as pl

measurements_file: Path = Path("../measurements-1000000000.txt")

(
    pl.scan_csv(  # pyright: ignore[reportUnknownMemberType]
        measurements_file,
        has_header=False,
        separator=";",
    )
    .select("column_1")
    .unique()
    .sink_csv("unique_stations.csv", include_header=False)
)
