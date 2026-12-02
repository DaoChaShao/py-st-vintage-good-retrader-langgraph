#!/usr/bin/env python3.12
# -*- Coding: UTF-8 -*-
# @Time     :   2026/11/26 23:05
# @Author   :   Shawn
# @Version  :   Version 0.1.0
# @File     :   services.py
# @Desc     :

from sqlalchemy import insert, select, text
from sqlalchemy.ext.asyncio import AsyncEngine

from backend import (
    DECLARATION,
    SQLITE,
    YAML,
    DBType,
    ExecutionMode,
    InitEngine,
    PostgresSQLConfig,
    SQLiteConfig,
    load_yaml,
)


async def create_supabase_tables() -> None:
    """ Create Supabase Tables """
    print(YAML)
    print(load_yaml(YAML, DBType.POSTGRES))

    _yaml = load_yaml(YAML, DBType.POSTGRES)
    _config = PostgresSQLConfig(
        echo=_yaml.echo,
        user=_yaml.user,
        password=_yaml.password,
        host=_yaml.host,
        port=_yaml.port,
        database=_yaml.database,
        ssl=_yaml.ssl,
    )

    _postgres = InitEngine(_config)
    _engine = _postgres.engine
    if not isinstance(_engine, AsyncEngine):
        raise TypeError("Expected an AsyncEngine")

    try:
        async with _engine.begin() as connection:
            await connection.run_sync(DECLARATION.metadata.create_all)
    finally:
        await _postgres.async_dispose()
    print(DECLARATION.metadata.tables.keys())


def init_sqlite_engine() -> InitEngine:
    """ Initialise SQLite Engine """
    _yaml = load_yaml(YAML, DBType.SQLITE)
    _config = SQLiteConfig(
        path=SQLITE,
        mode=ExecutionMode.ASYNC,
        echo=_yaml.echo,
        database=_yaml.database,
    )
    return InitEngine(_config)


def init_postgres_engine() -> InitEngine:
    """ Initialise PostgreSQL Engine """
    _yaml = load_yaml(YAML, DBType.POSTGRES)
    _config = PostgresSQLConfig(
        echo=_yaml.echo,
        user=_yaml.user,
        password=_yaml.password,
        host=_yaml.host,
        port=_yaml.port,
        database=_yaml.database,
        ssl=_yaml.ssl,
    )
    return InitEngine(_config)


async def migrate_data_from_sqlite_to_postgres(
        *,
        source: AsyncEngine,
        target: AsyncEngine,
) -> None:
    async with source.connect() as src, target.begin() as dst:
        for table in DECLARATION.metadata.sorted_tables:
            result = await src.execute(select(table))
            records = [dict(row) for row in result.mappings()]

            if records:
                await dst.execute(insert(table), records)

            print(f"{table.name}: {len(records)} records migrated")

            # Synchronise PostgreSQL primary key sequence
            await dst.execute(text(
                f"""
                    SELECT setval(
                        pg_get_serial_sequence('{table.name}', 'id'),
                        COALESCE(MAX(id), 1),
                        MAX(id) IS NOT NULL
                    )
                    FROM "{table.name}"
                    """
            ))
