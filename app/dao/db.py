import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DB_PATH = os.path.join(BASE_DIR, "weather.db")

def insert_weather_record(city,temperature,condition,fetch_time,source="心知天气"):
#     conn=sqlite3.connect(DB_PATH)# 打开一个数据库
#     cursor=conn.cursor()#cursor就是数据库的操作手
#     # id 列名 INTEGER 整数 PRIMARY KEY （主键） AUTOINCREMENT（自动＋1）,
#     cursor.execute("""
#                    CREATE TABLE IF NOT EXISTS weather_records(
#                    id INTEGER PRIMARY KEY AUTOINCREMENT,        
#                    city TEXT,
#                    temperature TEXT,
#                    condition TEXT,
#                    fetch_time TEXT,
#                    source TEXT
                   
                   
#                    )    """)
    
#     cursor.execute("""
#                     INSERT INTO weather_records (city,temperature,condition,fetch_time,source)
#                     VALUES(?,?,?,?,?)  
# """,(city,temperature,condition,fetch_time,source))      #表中插入这些数据 ？起到占位符作用     参数数据
#     conn.commit()
#     conn.close()
#    # print("数据库路径",os.path.abspath("weather.db"))
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS weather_records(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT,
                temperature TEXT,
                condition TEXT,
                fetch_time TEXT,
                source TEXT
            )
        """)
        
        cursor.execute("""
            INSERT INTO weather_records (city,temperature,condition,fetch_time,source)
            VALUES(?,?,?,?,?)  
        """, (city, temperature, condition, fetch_time, source))
        
        conn.commit()
        print(f"✅ 写入数据库成功: {city}, {temperature}, {condition}, {fetch_time}")
        print("路径为",DB_PATH)
    except Exception as e:
        print(f"❌ 写入数据库失败: {e}")
    finally:
        conn.close()    




def query_all_weather():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT city, temperature, condition, fetch_time 
    FROM weather_records
    """)

    rows = cursor.fetchall()
    conn.close()

    results = []

    for row in rows:
        results.append({
            "city": row[0],
            "temperature": row[1],
            "condition": row[2],
            "time": row[3]
        })

    return results


def query_by_city(city):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT city, temperature, condition, fetch_time
    FROM weather_records
    WHERE city = ?
    """, (city,))

    rows = cursor.fetchall()
    print("查询数据库路径:" + DB_PATH)
    conn.close()
    
    result = []
    for row in rows:
        result.append({
            "city": row[0],
            "temperature": row[1],
            "condition": row[2],
            "time": row[3]
        })

    return result


def query_latest(city):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT city, temperature, condition, fetch_time
    FROM weather_records
    WHERE city = ?
    ORDER BY fetch_time DESC
    LIMIT 1
    """, (city,))

    row = cursor.fetchone()
    print("查询数据库路径:" + DB_PATH)
    conn.close()

    result = []
    
    result.append({
            "city": row[0],
            "temperature": row[1],
            "condition": row[2],
            "time": row[3]
        })

    return result





if __name__=="__main__":
    
    print("shujuchushihuawanquan")