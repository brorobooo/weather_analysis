from flask_wtf import FlaskForm
from wtforms import  PasswordField, SubmitField, BooleanField
from wtforms.validators import Email, EqualTo, ValidationError, Length, Regexp
from app.models import User
from wtforms import StringField, DateField
from wtforms.validators import DataRequired
from wtforms import SelectField

class LoginForm(FlaskForm):
    email = StringField('邮箱', validators=[
        DataRequired(message='邮箱不能为空'),
        Email(message='请输入有效的邮箱地址')
    ])
    password = PasswordField('密码', validators=[
        DataRequired(message='密码不能为空')
    ])
    remember = BooleanField('保持登录')
    submit = SubmitField('登录')

class RegistrationForm(FlaskForm):
    username = StringField('用户名', validators=[
        DataRequired(message='用户名不能为空')
    ])
    email = StringField('邮箱', validators=[
        DataRequired(message='邮箱不能为空'),
        Email(message='请输入有效的邮箱地址')
    ])
    password = PasswordField('密码', validators=[
        DataRequired(message='密码不能为空')
    ])
    confirm_password = PasswordField('确认密码', validators=[
        DataRequired(message='确认密码不能为空'),
        EqualTo('password', message='两次输入的密码不一致')
    ])
    submit = SubmitField('注册')

    def validate_email(self, field):
        if User.query.filter_by(email=field.data).first():
            raise ValidationError('该邮箱已被注册')

    def validate_username(self, field):
        if User.query.filter_by(username=field.data).first():
            raise ValidationError('该用户名已被占用')

class AdminLoginForm(FlaskForm):
    email = StringField('邮箱', validators=[DataRequired(), Email()])
    password = PasswordField('密码', validators=[DataRequired()])
    remember = BooleanField('记住我')


class ChangePasswordForm(FlaskForm):
    old_password = PasswordField('原密码', validators=[DataRequired('原密码不能为空')])
    new_password = PasswordField('新密码', validators=[
        DataRequired('新密码不能为空'),
        Length(min=8, message='密码长度至少8位'),
        Regexp(
            r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d).+$',
            message='密码需包含至少一个大写字母、一个小写字母和一个数字'
        )
    ])
    confirm_password = PasswordField('确认新密码', validators=[
        DataRequired('请确认新密码'),
        EqualTo('new_password', message='两次输入的密码不一致')
    ])

class ChangeEmailForm(FlaskForm):
    new_email = StringField('新邮箱', validators=[
        DataRequired(message='邮箱不能为空'),
        Email(message='请输入有效的邮箱地址')
    ])
    password = PasswordField('当前密码', validators=[
        DataRequired(message='需要验证当前密码')
    ])
    submit = SubmitField('更换邮箱')

class HistoryAnalysisForm(FlaskForm):
    city = StringField('城市', validators=[DataRequired()])
    time_grain = SelectField(
        '统计粒度',
        choices=[('year', '按年统计'), ('month', '按月统计')],
        default='year'
    )
    year = SelectField(
        '年份',
        choices=[(str(y), f'{y}年') for y in range(2010, 2026)],
        default='2023'
    )
    month = SelectField(  # 确保月份字段存在
        '月份',
        choices=[(str(m).zfill(2), f'{m}月') for m in range(1, 13)],
        default='01'
    )
    submit = SubmitField('查询')