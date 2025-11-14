import pymysql
import requests
import json
import time

# from apscheduler.schedulers.blocking import BlockingScheduler

# 数据库配置
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "root",
    "database": "weather_system",
    "charset": "utf8mb4"
}

def read_china_city_codes():
    """读取城市编码文件"""
    try:
        with open("china.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except Exception as e:
        print(f"读取城市编码失败: {str(e)}")
        return {}


def crawl_current_weather(city_id):
    """调用和风天气API"""
    base_url = "https://devapi.qweather.com/v7/weather/now"
    key = "181a96f7e5b1499d8a914737c2c1dfda"

    try:
        response = requests.get(
            f"{base_url}?location={city_id}&key={key}", timeout=10
        )
        data = response.json()

        if data.get("code") == "200":
            return data.get("now")
        print(f"API错误: {data.get('message', '未知错误')} (城市ID: {city_id})")
        return None
    except Exception as e:
        print(f"请求异常: {str(e)}")
        return None


def save_current_weather_to_database(city_name, weather_data):
    """保存数据到 weatherdata 表（自动覆盖旧数据）"""
    required_fields = [
        "obsTime", "temp", "feelsLike", "text", "windScale", "humidity", "vis"
    ]
    if not all(key in weather_data for key in required_fields):
        print(f"字段缺失：{weather_data}")
        return False

    try:
        connection = pymysql.connect(**db_config)
        cursor = connection.cursor()
        # 插入或更新同一城市的最新数据
        sql = '''
            INSERT INTO weatherdata (
                城市, 时间, 温度, 体感温度, 天气情况,
                风力等级, 湿度, 能见度
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
                时间 = VALUES(时间),
                温度 = VALUES(温度),
                体感温度 = VALUES(体感温度),
                天气情况 = VALUES(天气情况),
                风力等级 = VALUES(风力等级),
                湿度 = VALUES(湿度),
                能见度 = VALUES(能见度)
        '''
        values = (
            city_name,
            weather_data["obsTime"],
            float(weather_data["temp"]),
            float(weather_data["feelsLike"]),
            weather_data["text"],
            str(weather_data["windScale"]),
            int(weather_data["humidity"]),
            int(weather_data["vis"])
        )
        cursor.execute(sql, values)
        connection.commit()
        print(f"✅ 已更新：{city_name}")
        return True
    except pymysql.Error as err:
        print(f"数据库错误: {err}")
        return False
    finally:
        if connection:
            cursor.close()
            connection.close()

if __name__ == "__main__":
    # 每次运行前清空表，保证只保留最新抓取的数据
    try:
        conn = pymysql.connect(**db_config)
        cur = conn.cursor()
        cur.execute("TRUNCATE TABLE weatherdata")
        conn.commit()
        print("✅ weatherdata 表已清空，开始新一轮爬取。")
    except pymysql.Error as e:
        print(f"清空数据表失败: {e}")
    finally:
        cur.close()
        conn.close()

    # 手动执行爬取
    cities = read_china_city_codes()
    for city_name, city_id in cities.items():
        data = crawl_current_weather(city_id)
        if data:
            save_current_weather_to_database(city_name, data)
            time.sleep(0.6)  # 降低 API 请求频率

    # 如果需要启用定时爬取，请取消以下注释：
    # scheduler = BlockingScheduler()
    #
    # 添加定时任务：每小时执行一次爬取
    # scheduler.add_job(
    #     lambda: [
    #         (data := crawl_current_weather(cid)) and save_current_weather_to_database(cn, data)
    #         for cn, cid in read_china_city_codes().items()
    #     ],
    #     'interval', hours=1, id='weather_job'
    # )
    #
    # 启动调度器
    # print("已启动定时爬取，每小时执行一次。按 Ctrl+C 停止。")
    # try:
    #     scheduler.start()
    # except (KeyboardInterrupt, SystemExit):
    #     print("定时爬取已停止。")
