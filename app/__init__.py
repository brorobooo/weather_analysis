# dataschool/app/__init__.py
from flask import Flask
from flask_migrate import Migrate
from app.extensions import db, login_manager, cache, init_extensions
from app.routes.main import main_bp
from app.routes.map import map_bp  # 确保导入了 map_bp

migrate = Migrate()

def create_app(config_class='config.Config'):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # 初始化扩展
    init_extensions(app)

    # 注册蓝图
    from app.routes.auth import auth_bp
    from app.routes.main import main_bp
    from app.routes.admin import admin_bp
    app.register_blueprint(map_bp, url_prefix='/map')  # 确保只注册一次
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(admin_bp, url_prefix='/admin')

    # 数据库迁移初始化
    migrate.init_app(app, db)
    return app
