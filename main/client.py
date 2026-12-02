#!/usr/bin/env python3.12
# -*- Coding: UTF-8 -*-
# @Time     :   2026/11/19 17:02
# @Author   :   Shawn
# @Version  :   Version 0.1.0
# @File     :   client.py
# @Desc     :

import sys
from pathlib import Path

BASE_DIR: Path = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

from frontend import async_configue_page, async_navigate_pages


def main() -> None:
    """ python -m streamlit run main/client.py """
    async_configue_page()
    async_navigate_pages()


if __name__ == "__main__":
    main()
