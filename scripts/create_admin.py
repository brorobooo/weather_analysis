#!/usr/bin/env python3
"""
管理员账户初始化脚本（增强版）
功能：
1. 创建初始管理员账户
2. 支持密码复杂度验证
3. 完善的错误处理机制
4. 彩色终端输出
"""

import sys
from termcolor import cprint
from werkzeug.security import generate_password_hash
from app import create_app, db
from app.models import User

# -------------------------------- 配置项 --------------------------------
DEFAULT_ADMIN = {
    "username": "admin",
    "email": "admin@weather.com",
    "password": "Admin@1234",  # 更安全的默认密码
    "role": "admin"
}


# -------------------------------- 功能函数 --------------------------------
def validate_password_complexity(password):
    """密码复杂度验证"""
    if len(password) < 8:
        raise ValueError("密码长度至少8位")
    if not any(c.isupper() for c in password):
        raise ValueError("密码必须包含大写字母")
    if not any(c.islower() for c in password):
        raise ValueError("密码必须包含小写字母")
    if not any(c.isdigit() for c in password):
        raise ValueError("密码必须包含数字")
    return True


def create_initial_admin():
    """创建初始管理员"""
    app = create_app()

    with app.app_context():
        try:
            cprint("=" * 50, "cyan")
            cprint("正在初始化管理员账户...", "cyan", attrs=["bold"])
            cprint("=" * 50, "cyan")

            # 检查现有管理员
            existing_admin = User.query.filter(
                (User.username == DEFAULT_ADMIN["username"]) |
                (User.email == DEFAULT_ADMIN["email"])
            ).first()

            if existing_admin:
                cprint("[状态] 管理员账户已存在", "yellow")
                cprint(f"用户名: {existing_admin.username}", "white")
                cprint(f"邮  箱: {existing_admin.email}", "white")
                cprint(f"角  色: {existing_admin.role}", "white")
                return True

            # 创建新管理员
            validate_password_complexity(DEFAULT_ADMIN["password"])

            new_admin = User(
                username=DEFAULT_ADMIN["username"],
                email=DEFAULT_ADMIN["email"],
                role=DEFAULT_ADMIN["role"]
            )
            new_admin.set_password(DEFAULT_ADMIN["password"])

            db.session.add(new_admin)
            db.session.commit()

            cprint("[成功] 管理员账户创建成功！", "green", attrs=["bold"])
            cprint(f"用户名: {new_admin.username}", "white")
            cprint(f"邮  箱: {new_admin.email}", "white")
            cprint(f"初始密码: {DEFAULT_ADMIN['password']}", "yellow")
            cprint("请首次登录后立即修改密码！", "red", attrs=["bold"])
            return True

        except Exception as e:
            db.session.rollback()
            cprint("[错误] 管理员创建失败！", "red", attrs=["bold"])
            cprint(f"错误类型: {type(e).__name__}", "white")
            cprint(f"错误详情: {str(e)}", "white")

            error_messages = {
                "OperationalError": [
                    "1. 检查数据库服务是否运行",
                    "2. 验证 config.py 中的数据库连接配置",
                    "3. 确认数据库用户权限"
                ],
                "ProgrammingError": [
                    "1. 检查数据库表结构是否与模型一致",
                    "2. 确认是否已运行数据库迁移"
                ],
                "ValueError": [
                    "密码复杂度要求：",
                    "  - 至少8位长度",
                    "  - 包含大写字母",
                    "  - 包含小写字母",
                    "  - 包含数字"
                ]
            }

            cprint("\n常见解决方案：", "cyan")
            for msg in error_messages.get(type(e).__name__, ["请检查数据库日志获取详细信息"]):
                cprint(f"  {msg}", "white")

            sys.exit(1)


if __name__ == "__main__":
    create_initial_admin()