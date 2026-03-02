import os
class Config:
    API_KEY = os.getenv("API_KEY")
    REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
    REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
    DATABASE_PATH = os.getenv("DATABASE_PATH", "weather.db")

# 城市配置
CITIES = [
    {"name": "常州", "code": "changzhou"},
    {"name": "南京", "code": "nanjing"},
    {"name": "合肥", "code": "hefei"},
    {"name": "北京", "code": "beijing"},
]

# 应用配置
SAVE_DIR = "weather_data"
LANGUAGE = "zh-Hans"
UNIT = "c"
TIMEOUT = 10

TIME='07:00'

#访问路由      http://127.0.0.1:5000/weather/