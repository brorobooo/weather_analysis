from pymysql import connect
from collections import defaultdict
from pymysql.cursors import DictCursor

def create_connection():
    """创建数据库连接"""
    return connect(
        host='localhost',
        user='root',
        password='root',  # 根据你的实际密码修改
        database='weather_system',
        port=3306,
        charset='utf8mb4',
        cursorclass=DictCursor  # 返回字典格式
    )

def city_tem(data='温度', date=None):
    """获取省份天气数据（增强版）"""
    try:
        conn = create_connection()
        with conn.cursor() as cursor:
            # 构建动态查询
            sql = """
                SELECT 
                    城市,
                    ROUND(AVG(温度),1) AS 温度,
                    ROUND(AVG(体感温度),1) AS 体感温度,
                    MAX(风力等级) AS 风力等级,
                    ROUND(AVG(湿度),1) AS 湿度
                FROM weatherdata
                {where_clause}
                GROUP BY 城市
            """.format(
                where_clause=f"WHERE DATE(时间) = '{date}'" if date else ""
            )

            cursor.execute(sql)
            city_data = cursor.fetchall()

        # 省份-城市映射（完整版）
        province_map = {
            '北京': '北京',
            '天津': '天津',
            '河北': '石家庄',
            '山西': '太原',
            '内蒙古': '呼和浩特',
            '辽宁': '沈阳',
            '吉林': '长春',
            '黑龙江': '哈尔滨',
            '上海': '上海',
            '江苏': '南京',
            '浙江': '杭州',
            '安徽': '合肥',
            '福建': '福州',
            '江西': '南昌',
            '山东': '济南',
            '河南': '郑州',
            '湖北': '武汉',
            '湖南': '长沙',
            '广东': '广州',
            '广西': '南宁',
            '海南': '海口',
            '重庆': '重庆',
            '四川': '成都',
            '贵州': '贵阳',
            '云南': '昆明',
            '西藏': '拉萨',
            '陕西': '西安',
            '甘肃': '兰州',
            '青海': '西宁',
            '宁夏': '银川',
            '新疆': '乌鲁木齐',
            '台湾': '台北',
            '香港': '香港',
            '澳门': '澳门',
        }

        # 聚合省份数据
        province_stats = defaultdict(list)
        for record in city_data:
            city = record['城市']
            for province, cities in province_map.items():
                if city in cities:
                    province_stats[province].append(record)
                    break

        # 计算省份平均值
        result = {}
        for province, records in province_stats.items():
            if records:
                result[province] = {
                    '温度': round(sum(r['温度'] for r in records) / len(records), 1),
                    '湿度': round(sum(r['湿度'] for r in records) / len(records), 1),
                    '风力等级': max(r['风力等级'] for r in records)
                }
        return result

    except Exception as e:
        print(f"数据库操作失败: {str(e)}")
        return {}
    finally:
        if conn:
            conn.close()