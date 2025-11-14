from flask import Blueprint, render_template, jsonify, request
from app.models import ProvinceWeatherMap
from app import db

# 注册蓝图
map_bp = Blueprint('map', __name__)

# 地图页面视图
@map_bp.route('/map')
def weather_map():
    return render_template('map.html')  # 页面展示地图

# 地图数据接口，供前端 JS 获取数据
@map_bp.route('/api/map_data')
def get_map_data():
    data_type = request.args.get('type', '温度')  # 支持：温度、湿度、风力、能见度

    # 查询所有省份数据
    records = ProvinceWeatherMap.query.all()

    # 构造前端需要的 JSON 数据结构
    result = {}
    for r in records:
        result[r.province] = {
            '温度': r.temperature,
            '湿度': r.humidity,
            '风力': r.wind,
            '能见度': r.visibility
        }

    print(f"✅ 返回了 {len(result)} 个省份的 {data_type} 数据")
    return jsonify(result)
