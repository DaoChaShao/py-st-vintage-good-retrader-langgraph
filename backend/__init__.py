#!/usr/bin/env python3.12
# -*- Coding: UTF-8 -*-
# @Time     :   2026/11/17 23:11
# @Author   :   Shawn
# @Version  :   Version 0.1.0
# @File     :   __init__.py.py
# @Desc     :

"""
***************************************************************
Backend Package
---------------------------------------------------------------
This package provides:

+ dbkit: Database configuration, connection management,
  session handling, and data access utilities.
+ fastapi: RESTful API endpoints, request validation,
  business logic and backend service management.

It serves as the backend layer for database operations,
business logic processing, and communication with frontend
applications through HTTP APIs.
***************************************************************
"""

__author__ = "Shawn Yu"
__version__ = "0.1.0"

from .base import DECLARATION
from .config import PostgresSQLConfig, SQLiteConfig
from .constants import SQLITE, YAML
from .dbkit import (
    InitSession,
    count_records,
    create_db,
    delete_table_records,
    drop_tables,
    eliminate_db,
    read_records,
    table_ready,
)
from .engines import InitEngine
from .fapi import InitAsyncSession
from .models import Goods, User
from .schemas import PostgresSQL, SQLite
from .services import load_yaml
from .types import DBType, ExecutionMode

__all__ = [
    "DECLARATION",

    # Sync Database
    "InitEngine",
    "InitSession",
    "count_records",
    "create_db",
    "delete_table_records",
    "drop_tables",
    "eliminate_db",
    "read_records",
    "table_ready",

    "SQLiteConfig",
    "PostgresSQLConfig",

    "SQLITE",
    "YAML",

    # Async Database
    "InitEngine",
    "InitAsyncSession",

    # Models
    "Goods",
    "User",

    "load_yaml",

    # Schemas
    "SQLite",
    "PostgresSQL",

    "DBType",
    "ExecutionMode",
]
