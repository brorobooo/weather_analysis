# Weather Analysis 气象数据分析平台

## 项目简介

Weather_Analysis 是一个集气象数据爬取、存储、分析与可视化于一体的综合性平台。该项目通过爬取历史及实时天气数据，利用数据库进行高效存储，并通过直观的可视化图表展示天气趋势、分布特征等关键信息，为用户提供全面的气象数据分析服务。

## 核心功能

- **数据采集**：自动爬取全国各城市历史及实时天气数据
- **数据存储**：基于MySQL数据库的结构化数据存储与管理
- **可视化分析**：通过多种图表（折线图、柱状图、饼图等）展示气象数据
- **用户管理**：支持管理员账户创建与权限管理
- **历史查询**：按城市、时间粒度（年/月）查询历史气象数据
- **数据大屏**：实时展示全国气象数据统计与分布情况


## 技术栈

- **后端**：Python、Flask、SQLAlchemy
- **前端**：HTML、CSS、JavaScript、Bootstrap、Chart.js、pyecharts
- **数据库**：MySQL
- **数据爬取**：自定义爬虫框架
- **开发工具**：PyCharm

## 安装与部署

### 环境要求

- Python 3.8+
- MySQL 5.7+
- 相关依赖包（见requirements.txt）

### 安装步骤

1. **安装依赖包**
```bash
pip install -r requirements.txt
```

2. **配置数据库**
   - 创建MySQL数据库
   - 修改项目中的数据库配置（config.py中的DB_CONFIG）

3. **初始化数据库**
```bash
# 创建数据库表结构
python scripts/init_db.py

# 执行数据库迁移（如需）
flask db upgrade
```

4. **创建管理员账户**
```bash
python scripts/create_admin.py
```

5. **启动应用**
```bash
flask run
# 或
python app.py
```


## 目录结构与文件功能说明

### 根目录文件

| 文件路径                | 功能描述                                                                 |
|-------------------------|--------------------------------------------------------------------------|
| `app.py`                | 应用程序入口点，通过`create_app()`初始化Flask应用并定义启动逻辑（`app.run()`） |
| `city.json`             | 存储城市基础数据（名称、编码等），供爬虫和前端城市选择功能使用             |
| `config.py`             | 项目核心配置文件，包含数据库连接信息（DB_CONFIG）、Flask密钥等配置         |
| `requirements.txt`      | 项目依赖清单，记录运行所需Python包及版本（如flask、pymysql等）             |
| `weather_system.sql`    | 数据库初始化脚本，定义表结构（如history_weather、user表）                 |
| `__pycache__/`          | Python自动生成的字节码缓存目录，加速模块重复加载（无需手动修改）           |


### `spider/` 文件夹（爬虫模块）

| 文件路径                          | 功能描述                                                                 |
|-----------------------------------|--------------------------------------------------------------------------|
| `spider/china.json`               | 存储中国省份、城市的地理/行政区域数据，为爬虫提供区域划分依据             |
| `spider/city.json`                | 详细城市信息（ID、拼音等），辅助爬虫精准定位目标城市                       |
| `spider/province_city.json`       | 省份与城市的映射关系（如“广东省”对应“广州、深圳”），用于批量爬取           |
| `spider/province_weather_map.py`  | 处理省份与天气数据的关联逻辑，将城市级数据聚合为省份级统计数据             |
| `spider/tianqilishi.py`           | 历史天气数据爬取与存储模块，包含`save_to_mysql`函数，将数据写入数据库      |
| `spider/weatherdata.py`           | 实时天气数据处理模块，提供`read_china_city_codes`函数读取城市编码文件      |


### `app/` 文件夹（应用核心模块）

| 文件路径                          | 功能描述                                                                 |
|-----------------------------------|--------------------------------------------------------------------------|
| `app/Utils/`                      | 通用工具函数目录                                                         |
| `app/Utils/weather_utils.py`      | 天气数据处理工具，如`city_tem`函数聚合省份级天气数据（平均温度、湿度等）   |
| `app/__pycache__/`                | `app`模块的字节码缓存目录，加速内部模块加载                               |
| `app/chart_utils.py`              | 可视化图表生成工具，定义风力分布环形图等图表的生成逻辑（如`generate_wind_ring_chart`） |
| `app/extensions.py`               | 扩展初始化配置，统一初始化数据库（db）、登录管理（login_manager）等扩展，并初始化默认管理员 |
| `app/forms.py`                    | 表单定义模块，存放用户输入验证表单（如登录表单、密码修改表单）             |
| `app/models.py`                   | 数据模型定义（ORM），映射数据库表结构（如`User`用户模型、`WeatherHistory`历史天气模型） |
| `app/routes/`                     | 路由处理目录，存放各页面的请求处理逻辑                                   |
| `app/routes/admin.py`             | 管理员路由，处理仪表盘（`/dashboard`）、用户管理、天气数据编辑等功能       |
| `app/routes/auth.py`              | 认证路由，处理用户注册（`/register`）、登录等认证逻辑                     |
| `app/routes/main.py`              | 主页面路由，包含首页（`/index`）、欢迎页（`/welcome`）、个人中心（`/profile`）等核心页面 |
| `app/routes/map.py`               | 地图相关路由，提供天气地图页面（`/map`）和地图数据接口（`/api/map_data`）  |
| `app/routes/__init__.py`          | 路由蓝图注册工具，统一注册`auth_bp`、`main_bp`等蓝图                      |
| `app/static/`                     | 静态资源目录，存放前端CSS、JS、图片等文件                                 |
| `app/static/css/main.css`         | 自定义样式表，定义页面布局、组件样式（如卡片、图表容器动画效果）           |
| `app/templates/`                  | HTML模板目录，存放页面结构文件                                           |
| `app/templates/index.html`        | 首页模板，展示天气统计卡片（晴天、雨天数量）和可视化图表                  |
| `app/templates/welcome.html`      | 欢迎页模板，介绍平台功能（天气地图、数据大屏等）并提供入口引导             |
| `app/templates/admin/dashboard.html` | 管理员仪表盘模板，展示用户和天气数据的分页列表                           |
| `app/templates/dashboard.html`    | 数据大屏模板，包含图表自动刷新、数据导出（CSV）等功能                     |
| `app/__init__.py`                 | 应用初始化模块，通过`create_app()`创建Flask应用并注册蓝图                 |


### `.idea/` 文件夹（IDE配置）

| 文件路径                          | 功能描述                                                                 |
|-----------------------------------|--------------------------------------------------------------------------|
| `.idea/misc.xml`                  | PyCharm项目配置，记录Python解释器版本等信息                               |
| `.idea/vcs.xml`                   | 版本控制配置，指定项目使用Git进行版本管理                                 |
| `.idea/modules.xml`               | 项目模块配置，定义IDE识别的项目模块结构                                   |
| `.idea/dbnavigator.xml`           | 数据库工具（DBNavigator）配置，记录数据库连接、查询过滤等偏好设置         |
| `.idea/weather_analysis.iml`      | 项目模块描述文件，PyCharm用于识别项目类型和结构                           |
| `.idea/.gitignore`                | IDE忽略文件配置，指定无需纳入Git版本控制的文件（如临时文件、缓存）         |


### `scripts/` 文件夹（工具脚本）

| 文件路径                          | 功能描述                                                                 |
|-----------------------------------|--------------------------------------------------------------------------|
| `scripts/create_admin.py`         | 管理员账户初始化脚本，支持密码复杂度验证（长度、大小写、数字）和错误处理   |
| `scripts/init_db.py`              | 数据库初始化脚本，用于创建数据库表结构（调用ORM模型）                     |


### `migrations/` 文件夹（数据库迁移）

| 文件路径                | 功能描述                                                                 |
|-------------------------|--------------------------------------------------------------------------|
| `migrations/`           | 由`Flask-Migrate`生成的数据库迁移文件目录，记录表结构变更历史（支持版本回滚和升级） |
| `migrations/env.py`     | 数据库迁移环境配置，定义迁移脚本生成规则（如检测 schema 变更）             |


## 使用指南

### 数据爬取

```python
# 示例：爬取并存储城市天气数据
from spider.tianqilishi import save_to_mysql
import pandas as pd

# 假设datas为包含天气数据的DataFrame
# save_to_mysql(datas, "北京")
```

### 数据分析

1. 登录系统（使用管理员账户）
2. 访问数据大屏查看全国气象概况
3. 进入历史分析页面，选择城市和时间粒度进行查询
4. 查看各类可视化图表，分析温度趋势、天气分布等信息

