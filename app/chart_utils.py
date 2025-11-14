from pyecharts.charts import Line, Pie, Bar
from pyecharts import options as opts

# ===================== 首页图表 =====================
def generate_temp_top10_chart(records):
    """全国最高温度TOP10（柱状图）"""
    temps = [r.温度 for r in records]
    city_labels = [r.城市 for r in records]  # ✅ 使用城市名作为 x 轴
    return (
        Bar(init_opts=opts.InitOpts(width="100%", height="350px"))
        .add_xaxis(city_labels)
        .add_yaxis("温度", temps, label_opts=opts.LabelOpts(position="top"))
        .set_global_opts(
            title_opts=opts.TitleOpts(title="全国最高温度TOP10"),
            xaxis_opts=opts.AxisOpts(axislabel_opts=opts.LabelOpts(rotate=30)),
            toolbox_opts=opts.ToolboxOpts(is_show=True),
            datazoom_opts=[opts.DataZoomOpts(type_="inside")]
        )
    )

def generate_temp_low_chart(records):
    """全国最低温度TOP10（柱状图）"""
    temps = [r.温度 for r in records]
    city_labels = [r.城市 for r in records]  # ✅ 使用城市名作为 x 轴
    return (
        Bar(init_opts=opts.InitOpts(width="100%", height="350px"))
        .add_xaxis(city_labels)
        .add_yaxis("温度", temps, label_opts=opts.LabelOpts(position="top"))
        .set_global_opts(
            title_opts=opts.TitleOpts(title="全国最低温度TOP10"),
            xaxis_opts=opts.AxisOpts(axislabel_opts=opts.LabelOpts(rotate=30)),
            toolbox_opts=opts.ToolboxOpts(is_show=True),
            datazoom_opts=[opts.DataZoomOpts(type_="inside")]
        )
    )

def generate_wind_pie_chart(records):
    """风速最大TOP10（饼图）"""
    wind_data = [(r.城市, float(r.风力等级.replace('级', ''))) for r in records]
    return (
        Pie(init_opts=opts.InitOpts(width="100%", height="350px"))
        .add("风速", wind_data, radius=["30%", "70%"])
        .set_global_opts(
            title_opts=opts.TitleOpts(title="全国风速TOP10"),
            legend_opts=opts.LegendOpts(orient="vertical", pos_top="15%", pos_right="5%")
        )
    )

def generate_humidity_ring_chart(records):
    """湿度最大TOP10（环形图）"""
    sorted_records = sorted(records, key=lambda x: x.湿度, reverse=True)[:10]
    data = [(r.城市, r.湿度) for r in sorted_records]
    return (
        Pie(init_opts=opts.InitOpts(width="100%", height="350px"))
        .add("", data, radius=["40%", "70%"])
        .set_global_opts(
            title_opts=opts.TitleOpts(title="全国湿度TOP10"),
            legend_opts=opts.LegendOpts(orient="vertical", pos_top="15%", pos_right="5%")
        )
    )

# ===================== 历史分析图表 =====================
def generate_history_temp_high_chart(records):
    """历史最高温度TOP10（折线图）"""
    sorted_records = sorted(records, key=lambda x: x.最高温度, reverse=True)[:10]
    dates = [r.日期.strftime("%Y-%m-%d") for r in sorted_records]
    temps = [r.最高温度 for r in sorted_records]
    return (
        Line(init_opts=opts.InitOpts(width="100%", height="350px"))
        .add_xaxis(dates)
        .add_yaxis("最高温度", temps, is_smooth=True)
        .set_global_opts(
            title_opts=opts.TitleOpts(title="历史最高温度TOP10"),
            xaxis_opts=opts.AxisOpts(axislabel_opts=opts.LabelOpts(rotate=45)),
            toolbox_opts=opts.ToolboxOpts(is_show=True),
            datazoom_opts=[opts.DataZoomOpts(type_="inside")]
        )
    )

def generate_history_temp_low_chart(records):
    """历史最低温度TOP10（折线图）"""
    sorted_records = sorted(records, key=lambda x: x.最低温度)[:10]
    dates = [r.日期.strftime("%Y-%m-%d") for r in sorted_records]
    temps = [r.最低温度 for r in sorted_records]
    return (
        Line(init_opts=opts.InitOpts(width="100%", height="350px"))
        .add_xaxis(dates)
        .add_yaxis("最低温度", temps, is_smooth=True)
        .set_global_opts(
            title_opts=opts.TitleOpts(title="历史最低温度TOP10"),
            xaxis_opts=opts.AxisOpts(axislabel_opts=opts.LabelOpts(rotate=45)),
            toolbox_opts=opts.ToolboxOpts(is_show=True),
            datazoom_opts=[opts.DataZoomOpts(type_="inside")]
        )
    )

def generate_weather_pie_chart(records):
    """天气情况统计TOP10（饼图）"""
    from collections import Counter
    weather_counter = Counter([r.天气 for r in records])
    data = weather_counter.most_common(10)
    return (
        Pie(init_opts=opts.InitOpts(width="100%", height="350px"))
        .add("天气", data, radius=["30%", "70%"])
        .set_global_opts(
            title_opts=opts.TitleOpts(title="天气类型分布TOP10"),
            legend_opts=opts.LegendOpts(orient="vertical", pos_top="15%", pos_right="5%")
        )
    )

def generate_wind_ring_chart(records):
    """风力风速TOP10（环形图）"""
    from collections import Counter
    import re
    wind_directions = Counter()
    for r in records:
        if '级' in r.风向:
            direction = re.sub(r'\d+级', '', r.风向)
            wind_directions[direction] += 1
    wind_top10 = wind_directions.most_common(10)
    return (
        Pie(init_opts=opts.InitOpts(width="100%", height="350px"))
        .add("风力", wind_top10, radius=["30%", "70%"])
        .set_global_opts(
            title_opts=opts.TitleOpts(title="风力分布TOP10"),
            legend_opts=opts.LegendOpts(orient="vertical", pos_top="15%", pos_right="5%")
        )
    )
