<p align="right">
  Language Switch / 语言选择：
  <a href="./README.zh-CN.md">🇨🇳 中文</a> | <a href="./README.md">🇬🇧 English</a>
</p>

**项目介绍**
---

**Vintage Goods** 是一款面向中古商品及二手商品交易管理的全栈 Web 应用，涵盖库存管理、商品采购、销售、补货、客户管理及利润追踪等核心业务功能。

该应用提供了一个集中式的交易管理平台，支持从商品采购、库存登记到商品销售及财务记录管理的完整交易生命周期，尤其适用于涉及多币种、汇率转换及跨境运输成本的跨境商品交易场景。

项目基于 Python、Streamlit、FastAPI 和 SQLAlchemy 开发，采用前后端分离架构，通过异步数据库访问机制和 RESTful API
实现数据交互。同时支持本地 SQLite 数据库和云端 PostgreSQL 数据库，以满足本地开发及云端部署的不同需求。

**核心功能**
---

- **库存管理（Inventory Management）** —— 支持商品登记、信息修改、商品删除、SKU 校验、关键词搜索、商品分类及库存状态筛选。
- **采购与销售管理（Purchase and Resale Management）** —— 支持商品采购、销售及补货等业务流程，实现商品全生命周期管理。
- **财务追踪（Financial Tracking）** —— 记录商品采购成本、交易价格、额外费用、汇率、运输费用及预期利润。
- **客户管理（Customer Management）** —— 管理客户姓名、性别及地理位置等信息，为跨境商品交易提供客户记录支持。
- **用户管理（User Management）** —— 支持用户注册、身份认证、密码哈希、JWT 签发、账户管理及基于角色的页面访问控制。
- **数据库管理（Database Management）** —— 支持异步 CRUD 操作、数据库初始化，以及从 SQLite 到 PostgreSQL 的数据迁移。
- **性能优化（Performance Optimisation）** —— 利用 Streamlit Session State 和数据缓存机制优化数据加载效率及用户交互体验。
- **数据校验（Data Validation）** —— 基于 Pydantic 实现 API 数据校验、类型约束及请求与响应模型定义，确保数据交互的规范性。

**技术架构**
---

项目采用模块化的三层架构（Three-tier Architecture），将表现层、应用层及数据层进行独立划分，以提高系统的可维护性、可扩展性及伸缩性。

| 技术模块        | 技术栈                                 |
|-------------|-------------------------------------|
| 编程语言        | Python 3.12                         |
| 前端开发        | Streamlit                           |
| 后端开发        | FastAPI, Uvicorn                    |
| API 通信      | RESTful APIs, HTTPS, Requests       |
| 数据校验        | Pydantic                            |
| 对象关系映射（ORM） | SQLAlchemy                          |
| 数据库         | SQLite, PostgreSQL                  |
| 异步数据库驱动     | aiosqlite, asyncpg                  |
| 身份认证与密码保护   | JWT, Argon2                         |
| 配置管理        | YAML, PyYAML                        |
| 依赖管理        | uv                                  |
| 代码质量管理      | Ruff                                |
| 版本控制        | Git, GitHub                         |
| 变更日志管理      | Conventional Commits, git-changelog |

**云端部署**
---

项目采用分布式云端部署架构，将前端、后端及数据库分别部署于独立的云服务平台，实现各应用组件的独立运行与维护。

| 应用组件               | 云服务平台                     |
|--------------------|---------------------------|
| 前端（Frontend）       | Streamlit Community Cloud |
| 后端（Backend）        | Render                    |
| 数据库（Database）      | Supabase PostgreSQL       |
| 源代码管理（Source Code） | GitHub                    |

云端前端通过基于 HTTPS 的 RESTful API 与 FastAPI 后端进行通信，后端则通过 SQLAlchemy 异步数据库访问层与 PostgreSQL
数据库进行交互，实现完整的云端数据处理流程。

数据库连接凭据通过 Render Secret Files 进行独立管理，与项目源代码分离。整个部署架构支持远程访问、云端数据持久化存储，以及基于同一
GitHub 代码仓库的前后端独立更新与部署。

**隐私声明**
---
本应用程序旨在处理您提供的数据以生成定制化的建议和结果。您的隐私至关重要。

**我们不会收集、存储或传输您的个人信息或数据。** 所有处理都在您的设备本地进行（在浏览器或运行时环境中），*
*数据永远不会发送到任何外部服务器或第三方。**

- **本地处理：** 您的数据永远不会离开您的设备。整个分析和生成过程都在本地进行。
- **无数据保留：** 由于没有数据传输，因此不会在任何服务器上存储数据。关闭应用程序通常会清除任何临时本地数据。
- **透明度：** 整个代码库都是开源的。我们鼓励您随时审查[代码](./)以验证您的数据处理方式。

总之，您始终完全控制和拥有自己的数据。

**许可声明**
---
本项目是开源的，可在 [BSD-3-Clause 许可证](LICENCE) 下使用。

简单来说，这是一个非常宽松的许可证，允许您几乎出于任何目的自由使用此代码，包括在专有项目中，只要您包含原始的版权和许可证声明。

欢迎随意分叉、修改并在此作品基础上进行构建！我们只要求您在适当的地方给予认可。

**环境设置**
---
本项目使用 **Python 3.12** 和 [uv](https://docs.astral.sh/uv/) 进行快速的依赖管理和虚拟环境处理。所需的 Python
版本会自动从 [.python-version](.python-version) 文件中检测到。

1. **安装 uv**：  
   如果您还没有安装 `uv`，可以使用以下命令安装：
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    # 此安装方法适用于 macOS 和 Linux。
    ```
   或者，您可以运行以下 PowerShell 命令来安装：
    ```bash
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    # 此安装方法适用于 Windows。
    ```

   **💡 推荐**：为了获得最佳体验，请将 `uv` 作为独立工具安装。避免在 `pip` 或 `conda` 环境中安装，以防止潜在的依赖冲突。

2. **添加依赖**：

- 添加主要（生产）依赖：
    ```bash
    uv add <package_name>
    # 这会自动更新 pyproject.toml 并安装包
    ```
- 添加开发依赖：
    ```bash
    uv add <package_name> --group dev
    # 示例：uv add ruff --group dev
    # 这会自动将包添加到 [project.optional-dependencies.dev] 部分
    ```
- 添加其他类型的可选依赖（例如测试、文档）：
    ```bash
    uv add <package_name> --group test
    uv add <package_name> --group docs
    ```
- 从 `requirements.txt` 文件导入依赖：
    ```bash
    uv add -r requirements.txt
    # 这会从 requirements.txt 读取包并将其添加到 pyproject.toml
    ```

3. **移除依赖**

- 移除主要（生产）依赖：
    ```bash
    uv remove <package_name>
    # 这会自动更新 pyproject.toml 并移除包
    ```
- 移除开发依赖：
    ```bash
    uv remove <package_name> --group dev
    # 示例：uv remove ruff --group dev
    # 这会从 [project.optional-dependencies.dev] 部分移除包
    ```
- 移除其他类型的可选依赖：
    ```bash
    uv remove <package_name> --group test
    uv remove <package_name> --group docs
    ```

4. **管理环境**

- 使用添加/移除命令后，同步环境：
    ```bash
    uv sync
    ```

**更新日志**
---
本项目使用 [git-changelog](https://github.com/pawamoy/git-changelog)
基于 [Conventional Commits](https://www.conventionalcommits.org/) 自动生成和维护更新日志。

1. **安装**
   ```bash
   pip install git-changelog
   # 或使用 uv 将其添加为开发依赖
   uv add git-changelog --group dev
   ```
2. **验证安装**
   ```bash
   pip show git-changelog
   # 或专门检查版本
   pip show git-changelog | grep Version
   ```
3. **配置**
   确保您在项目根目录有一个正确配置的 `pyproject.toml` 文件。配置应将 Conventional Commits 指定为更新日志样式。以下是示例配置：
   ```toml
   [tool.git-changelog]
   version = "0.1.0"
   style = "conventional-commits"
   output = "CHANGELOG.md"
   ```
4. **生成更新日志**
   ```bash
   git-changelog --output CHANGELOG.md
   # 或者使用 uv 运行
   uv run git-changelog --output CHANGELOG.md
   ```
   此命令会根据您的 git 历史记录创建或更新 `CHANGELOG.md` 文件。
5. **推送更改**
   ```bash
   git push origin main
   ```
   或者，使用您 IDE 的 Git 界面（例如，在许多编辑器中的 `Git → Push`）。
6. **注意**：

- 更新日志是根据您的提交消息遵循 Conventional Commits 规范自动生成的。
- 每当您想要更新更新日志时（通常在发布之前或进行重大更改之后），运行生成命令。
