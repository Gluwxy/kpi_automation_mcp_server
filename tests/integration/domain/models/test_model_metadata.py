from sqlalchemy.orm import configure_mappers

from kpi_mcp.domain.models.base import Base


def test_configure_mappers() -> None:
    """Ensure all ORM mappers configure without relationship or mapping errors."""
    configure_mappers()


def test_models_topological_order() -> None:
    """Ensure parent tables appear before child tables in sorted metadata."""
    seen_tables: set[str] = set()

    for table in Base.metadata.sorted_tables:
        for fk in table.foreign_keys:
            parent_table = fk.column.table.name
            if parent_table != table.name:
                assert parent_table in seen_tables, (
                    f"The table {table.name} appeared before its parent {parent_table}"
                )
        seen_tables.add(table.name)
