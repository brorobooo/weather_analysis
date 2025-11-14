from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_caching import Cache
from flask_migrate import Migrate

# 初始化核心扩展
db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message = None
cache = Cache()
migrate = Migrate()


def init_extensions(app):
    """扩展初始化（增加健康检查）"""
    # 数据库初始化
    db.init_app(app)

    # 登录管理
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    # 数据库迁移
    migrate.init_app(app, db)

    # 初始化基础数据
    with app.app_context():
        try:
            from app.models import User
            if not User.query.first():
                app.logger.info("初始化管理员账户...")
                admin = User(
                    username="admin",
                    email="admin@weather.com",
                    role="admin"
                )
                admin.set_password("Admin@1234")
                db.session.add(admin)
                db.session.commit()
        except Exception as e:
            app.logger.error(f"初始化数据失败: {str(e)}")


@login_manager.user_loader
def load_user(user_id):
    from app.models import User
    return User.query.get(int(user_id))