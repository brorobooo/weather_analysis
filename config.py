# # config.py
import os

class Config:
    DB_HOST = 'localhost'  # 数据库主机
    DB_USER = 'root'  # 数据库用户名
    DB_PASSWORD = 'root'  # 数据库密码
    DB_NAME = 'weather_system'  # 数据库名
    DB_PORT = 3306  # 端口
    # 数据库配置
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:root@localhost/weather_system'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = False
    SQLALCHEMY_RECORD_QUERIES = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_size': 20,
        'pool_recycle': 3600,
        'pool_pre_ping': True
    }
    # 安全配置
    CACHE_TYPE = 'SimpleCache'  # 添加缓存配置
    CACHE_DEFAULT_TIMEOUT = 300
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-key-123')
    # 天气API配置
    QWEATHER_API_HOST = "nw78kwmemq.re.qweatherapi.com"
    QWEATHER_API_KEY = os.getenv("QWEATHER_API_KEY", "181a96f7e5b1499d8a914737c2c1dfda")

