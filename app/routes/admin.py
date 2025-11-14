from flask import Blueprint, render_template, request, redirect, url_for, session, flash, abort
from flask_login import login_required, current_user, logout_user, login_user
from werkzeug.security import generate_password_hash, check_password_hash
from ..forms import LoginForm
from ..models import User, WeatherHistory
from .. import db
from functools import wraps
from datetime import datetime

admin_bp = Blueprint('admin', __name__)

def admin_required(func):
    @wraps(func)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'admin':
            abort(403)
        return func(*args, **kwargs)
    return decorated_function

@admin_bp.route('/login', methods=['GET', 'POST'])
def admin_login():
    form = LoginForm()
    if form.validate_on_submit():
        email = form.email.data
        password = form.password.data
        user = User.query.filter_by(email=email).first()
        if user and user.role == 'admin' and check_password_hash(user.password_hash, password):
            login_user(user)
            flash('管理员登录成功', 'success')
            return redirect(url_for('admin.dashboard'))
        else:
            flash('管理员账号或密码错误', 'danger')
    return render_template('auth/admin_login.html', form=form)

@admin_bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    user_page = request.args.get('user_page', 1, type=int)
    history_page = request.args.get('history_page', 1, type=int)
    users = User.query.paginate(page=user_page, per_page=10, error_out=False)
    history = WeatherHistory.query.paginate(page=history_page, per_page=10, error_out=False)
    return render_template('admin/dashboard.html', users=users, history=history)
@admin_bp.route('/edit_user_inline/<int:user_id>', methods=['POST'])
@login_required
@admin_required
def edit_user_inline(user_id):
    user = User.query.get_or_404(user_id)
    user.username = request.form['username']
    user.email = request.form['email']
    db.session.commit()
    flash('用户信息已更新', 'success')
    return redirect(url_for('admin.dashboard', user_page=request.args.get('user_page', 1)))

@admin_bp.route('/add_user', methods=['POST'])
@login_required
@admin_required
def add_user():
    username = request.form['username']
    email = request.form['email']
    password = request.form['password']
    role = request.form.get('role', 'user')
    hashed_password = generate_password_hash(password)
    new_user = User(username=username, email=email, password_hash=hashed_password, role=role)
    db.session.add(new_user)
    db.session.commit()
    flash('新用户添加成功', 'success')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/delete_user/<int:user_id>', methods=['POST'])
@login_required
@admin_required
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    flash('用户已删除')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/edit_history_weather/<int:weather_id>', methods=['POST'])
@login_required
@admin_required
def edit_history_weather(weather_id):
    weather = WeatherHistory.query.get_or_404(weather_id)
    weather.city = request.form['city']
    weather.date = datetime.strptime(request.form['date'], '%Y-%m-%d').date()
    weather.max_temp = request.form['max_temp']
    weather.min_temp = request.form['min_temp']
    weather.weather = request.form['weather']
    weather.wind = request.form['wind']
    db.session.commit()
    flash('历史天气记录已更新', 'success')
    return redirect(url_for('admin.dashboard', history_page=request.args.get('history_page', 1)))

@admin_bp.route('/add_history_weather', methods=['POST'])
@login_required
@admin_required
def add_history_weather():
    new_weather = WeatherHistory(
        city=request.form['city'],
        date=datetime.strptime(request.form['date'], '%Y-%m-%d').date(),
        max_temp=request.form['max_temp'],
        min_temp=request.form['min_temp'],
        weather=request.form['weather'],
        wind=request.form['wind']
    )
    db.session.add(new_weather)
    db.session.commit()
    flash('新历史天气数据添加成功', 'success')
    return redirect(url_for('admin.dashboard', history_page=request.args.get('history_page', 1)))

@admin_bp.route('/logout')
@login_required
@admin_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))
