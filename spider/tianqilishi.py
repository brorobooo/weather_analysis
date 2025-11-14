import requests
import re
import time as delay
from bs4 import BeautifulSoup
import pandas as pd
import pymysql
# from userUtils.query import save_to_mysql
import json

# 新增数据库配置（根据你的实际情况修改）
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "root",
    "database": "weather_system",
    "port": 3306,
    "charset": "utf8mb4"
}


def get_page(url, headers):
    # 原有代码不变
    html = requests.get(url, headers=headers)
    if html.status_code == 200:
        html.encoding = html.apparent_encoding
        return html.text
    else:
        print("Failed to fetch page:", url)
        return None


def parse_page(html):
    # 原有代码不变
    date_box = []
    max_temp = []
    min_temp = []
    weh = []
    wind = []
    bs = BeautifulSoup(html, 'html.parser')
    data = bs.find_all(class_='thrui')
    date = re.compile('class="th200">(.*?)</div>')
    tem = re.compile('class="th140">(.*?)</div>')
    time = re.findall(date, str(data))
    for item in time:
        date_box.append(item[:10])
    temp = re.findall(tem, str(data))
    for i in range(len(temp) // 4):
        max_temp.append(temp[i * 4 + 0])
        min_temp.append(temp[i * 4 + 1])
        weh.append(temp[i * 4 + 2])
        wind.append(temp[i * 4 + 3])
    return pd.DataFrame({
        '日期': date_box,
        '最高温度': max_temp,
        '最低温度': min_temp,
        '天气': weh,
        '风向': wind
    })


# 取消注释并修改save_to_mysql函数
def save_to_mysql(datas, city):
    try:
        # 建立数据库连接
        db = pymysql.connect(**DB_CONFIG)
        cursor = db.cursor()

        # 插入数据
        for i in range(len(datas)):
            date = datas.iloc[i, 0]
            max_temp = float(re.findall(r'\d+', datas.iloc[i, 1])[0])
            min_temp = float(re.findall(r'\d+', datas.iloc[i, 2])[0])
            weh = datas.iloc[i, 3]
            wind = datas.iloc[i, 4]

            sql = """
                INSERT INTO history_weather (城市, 日期, 最高温度, 最低温度, 天气, 风向)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            cursor.execute(sql, (city, date, max_temp, min_temp, weh, wind))

        db.commit()
        print(f"[数据库] {city} 数据存储成功")
    except Exception as e:
        db.rollback()
        print(f"[数据库] 存储失败: {str(e)}")
    finally:
        cursor.close()
        db.close()

def crawl_weather(city, code, time):
    url = f"http://lishi.tianqi.com/{code}/{time}.html"
    headers = {
        'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/'
                     '537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'
    }
    try:
        print(f"爬取中: {city} - {time}")
        html = get_page(url, headers)
        if html:
            datas = parse_page(html)
            save_to_mysql(datas, city)  # 直接调用存储函数
            delay.sleep(2)  # 适当调整延迟防止封IP
    except Exception as e:
        print(f"爬取失败: {city} - {time} | 错误: {str(e)}")


# 主程序
if __name__ == "__main__":
    with open('city.json', 'r', encoding='utf-8') as f:
        city_dict = json.load(f)

    time_list = [f"{year}{month:02d}"
                 for year in range(2020, 2022)
                 for month in range(1, 13)][:26]  # 自动生成时间列表

    for city, code in city_dict.items():
        for time in time_list:
            crawl_weather(city, code, time)