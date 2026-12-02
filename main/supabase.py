#!/usr/bin/env python3.12
# -*- Coding: UTF-8 -*-
# @Time     :   2026/11/26 21:59
# @Author   :   Shawn
# @Version  :   Version 0.1.0
# @File     :   supabase.py
# @Desc     :

from asyncio import run

from .services import (
    create_supabase_tables,
    init_postgres_engine,
    init_sqlite_engine,
    migrate_data_from_sqlite_to_postgres,
)


async def main() -> None:
    """ uv run python -m main.supabase """
    # Create Supabase Tables
    await create_supabase_tables()

    # Migrate Data from SQLite to PostgresSQL
    sqlite = init_sqlite_engine()
    postgres = init_postgres_engine()

    await migrate_data_from_sqlite_to_postgres(
        source=sqlite.engine,
        target=postgres.engine
    )
    await sqlite.async_dispose()
    await postgres.async_dispose()


if __name__ == "__main__":
    run(main())
