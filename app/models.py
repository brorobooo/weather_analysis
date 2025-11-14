from datetime import datetime
from .extensions import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

class UserSearchHistory(db.Model):
    __tablename__ = 'user_search_history'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    search_content = db.Column(db.String(500), nullable=False)
    search_time = db.Column(db.DateTime, default=datetime.utcnow)  # 使用 UTC 时间

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), default='user')
    last_email_update = db.Column(db.DateTime)
    last_password_update = db.Column(db.DateTime)  # 记录密码最后修改时间
    search_history = db.relationship('UserSearchHistory', backref='user', lazy=True)

    def set_password(self, password):
        """设置密码并自动更新修改时间"""
        self.password_hash = generate_password_hash(password)
        self.last_password_update = datetime.utcnow()  # 必须在此赋值

    def check_password(self, password):
        """验证密码"""
        return check_password_hash(self.password_hash, password)

class WeatherHistory(db.Model):
    __tablename__ = 'history_weather'
    id       = db.Column(db.Integer, primary_key=True)
    city     = db.Column('城市', db.String(50))
    date     = db.Column('日期', db.Date)
    max_temp = db.Column('最高温度', db.Float)
    min_temp = db.Column('最低温度', db.Float)
    weather  = db.Column('天气', db.String(50))
    wind     = db.Column('风向', db.String(50))

    #  添加中文字段访问别名（保持 chart_utils.py 不改也能用）
    @property
    def 城市(self):
        return self.city

    @property
    def 日期(self):
        return self.date

    @property
    def 最高温度(self):
        return self.max_temp

    @property
    def 最低温度(self):
        return self.min_temp

    @property
    def 天气(self):
        return self.weather

    @property
    def 风向(self):
        return self.wind

class WeatherData(db.Model):
    __tablename__ = 'weatherdata'
    id = db.Column(db.Integer, primary_key=True)
    城市 = db.Column(db.String(255))  # 与表字段完全一致
    时间 = db.Column(db.String(50))    # 改为字符串类型
    温度 = db.Column(db.Float)
    体感温度 = db.Column(db.Float)
    天气情况 = db.Column(db.String(255))
    风力等级 = db.Column(db.String(255))
    湿度 = db.Column(db.Float)
    能见度 = db.Column(db.Float)

class ProvinceWeatherMap(db.Model):
    __tablename__ = 'province_weather_map'

    id = db.Column(db.Integer, primary_key=True)
    province = db.Column(db.String(50), nullable=False, unique=True)
    temperature = db.Column(db.Float)
    humidity = db.Column(db.Float)
    wind = db.Column(db.Float)
    visibility = db.Column(db.Float)

    def to_dict(self):
        return {
            "温度": self.temperature,
            "湿度": self.humidity,
            "风力": self.wind,
            "能见度": self.visibility
        }
