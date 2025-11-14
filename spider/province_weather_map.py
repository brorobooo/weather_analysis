from app import create_app
from app.models import db, WeatherData, ProvinceWeatherMap
from sqlalchemy import func, text

# 实时数据爬取后的处理
# 用于城市归属省份（你可以继续扩充）
city_to_province = {
  "北京": "北京",
  "天津": "天津",
  "上海": "上海",
  "重庆": "重庆",
  "石家庄": "河北",
  "唐山": "河北",
  "秦皇岛": "河北",
  "邯郸": "河北",
  "太原": "山西",
  "大同": "山西",
  "呼和浩特": "内蒙古",
  "包头": "内蒙古",
  "沈阳": "辽宁",
  "大连": "辽宁",
  "长春": "吉林",
  "吉林": "吉林",
  "哈尔滨": "黑龙江",
  "齐齐哈尔": "黑龙江",
  "南京": "江苏",
  "苏州": "江苏",
  "无锡": "江苏",
  "杭州": "浙江",
  "宁波": "浙江",
  "合肥": "安徽",
  "芜湖": "安徽",
  "福州": "福建",
  "厦门": "福建",
  "南昌": "江西",
  "赣州": "江西",
  "济南": "山东",
  "青岛": "山东",
  "郑州": "河南",
  "洛阳": "河南",
  "武汉": "湖北",
  "宜昌": "湖北",
  "长沙": "湖南",
  "株洲": "湖南",
  "广州": "广东",
  "深圳": "广东",
  "中山": "广东",
  "珠海": "广东",
  "南宁": "广西",
  "桂林": "广西",
    "贺州": "广西",
    "柳州": "广西",
  "海口": "海南",
  "三亚": "海南",
  "成都": "四川",
  "绵阳": "四川",
  "贵阳": "贵州",
  "遵义": "贵州",
  "昆明": "云南",
  "大理": "云南",
  "红河": "云南",
  "曲靖": "云南",
  "拉萨": "西藏",
  "西安": "陕西",
  "咸阳": "陕西",
  "兰州": "甘肃",
  "酒泉": "甘肃",
  "西宁": "青海",
  "银川": "宁夏",
  "乌鲁木齐": "新疆",
  "香港": "香港",
  "澳门": "澳门",
  "台北": "台湾",
  "高雄": "台湾"
}
def update_province_weather_map():
    # 从 WeatherData 表中按城市聚合平均数据
    result = (
        db.session.query(
            WeatherData.城市.label("city"),
            func.avg(WeatherData.温度).label("temperature"),
            func.avg(WeatherData.湿度).label("humidity"),
            func.avg(WeatherData.能见度).label("visibility"),
            func.avg(func.substr(WeatherData.风力等级, 1, 1)).label("wind")
        )
        .group_by(WeatherData.城市)
        .all()
    )

    # 按省份收集城市数据
    province_data = {}
    for r in result:
        prov = city_to_province.get(r.city)
        if not prov:
            continue
        province_data.setdefault(prov, {"temp": [], "hum": [], "wind": [], "vis": []})
        province_data[prov]["temp"].append(r.temperature)
        province_data[prov]["hum"].append(r.humidity)
        province_data[prov]["wind"].append(r.wind)
        province_data[prov]["vis"].append(r.visibility)

    # 清空 province_weather_map 表，并重置 AUTO_INCREMENT
    # 使用 TRUNCATE 确保自动递增 id 从 1 开始
    try:
        # 使用 text() 包装原始 SQL 文本
        db.session.execute(text('TRUNCATE TABLE province_weather_map'))
        db.session.commit()
        print("✅ province_weather_map 表已重置并清空。")
    except Exception as e:
        db.session.rollback()
        print(f"清空省级表失败: {e}")
        return

    # 插入新的省级聚合数据
    for prov, vals in province_data.items():
        avg_temp = round(sum(vals["temp"]) / len(vals["temp"]), 1)
        avg_hum = round(sum(vals["hum"]) / len(vals["hum"]), 1)
        avg_wind = round(sum(vals["wind"]) / len(vals["wind"]), 1)
        avg_vis = round(sum(vals["vis"]) / len(vals["vis"]), 1)
        db.session.add(ProvinceWeatherMap(
            province=prov,
            temperature=avg_temp,
            humidity=avg_hum,
            wind=avg_wind,
            visibility=avg_vis
        ))

    db.session.commit()
    print("✅ 已成功更新省级天气数据")


# === 添加 Flask 上下文来运行 ===
if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        update_province_weather_map()
