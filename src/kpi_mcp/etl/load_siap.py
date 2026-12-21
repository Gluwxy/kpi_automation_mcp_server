import asyncio
from pathlib import Path

import psycopg

from kpi_mcp.core.config import get_settings
from kpi_mcp.core.db import get_async_engine
from kpi_mcp.core.logger import logger

COPY_SQL = """
    COPY siap_cultivos_anual (
        year, state_id, state, mun_id, municipality, cvegeo,
        cycle_id, cycle, water_regime_id, water_regime,
        crop_id, unit_id, crop, unit, product_form,
        planted_ha, harvested_ha, damaged_ha, production,
        yield, value_mxn, price_per_unit, total_loss, n_source_rows
    )
    FROM STDIN
    WITH (FORMAT csv, HEADER true, DELIMITER ',')
"""


def year_from_filename(file: Path) -> int:
    # siap_gto_mun_2003.csv -> 2003
    return int(file.stem.rsplit("_", 1)[-1])


async def load_csv(data_dir: Path | None = None) -> None:
    data_dir = Path(data_dir if data_dir is not None else get_settings().data_dir)
    csv_files = sorted(data_dir.glob("siap_gto_mun_*.csv"))

    if not csv_files:
        logger.warning("No CSV found to import")
        return

    # Everything runs in a single transaction: engine.begin() commits on
    # success and rolls back automatically if any exception is raised.
    async with get_async_engine().begin() as connection:
        sync_connection = await connection.get_raw_connection()
        raw = sync_connection.driver_connection
        if not isinstance(raw, psycopg.AsyncConnection):
            raise RuntimeError(f"Expected async psycopg connection: {type(raw)}")
        try:
            async with raw.cursor() as cursor:
                for file in csv_files:
                    year = year_from_filename(file)
                    logger.info(f"Importing file: {file} (year {year}) into database")

                    # Replace the whole year so the load can be re-run safely.
                    await cursor.execute(
                        "DELETE FROM siap_cultivos_anual WHERE year = %s", (year,)
                    )
                    logger.info(
                        f"Deleted {cursor.rowcount} existing rows for year {year}"
                    )

                    with open(file, "rb") as f:
                        async with cursor.copy(COPY_SQL) as copy:
                            while chunk := f.read(1 << 16):
                                await copy.write(chunk)

                    logger.info(
                        f"{file} imported successfully! ({cursor.rowcount} rows)"
                    )

        except psycopg.Error as e:
            logger.warning(f"Import failed, rolling back: {e}")
            raise


def main() -> None:
    asyncio.run(load_csv())


if __name__ == "__main__":
    main()
