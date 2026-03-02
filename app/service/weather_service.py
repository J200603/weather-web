from app.dao.db import query_all_weather,query_by_city,query_latest
from app.exceptions import BusinessException
def get_all_weather_service():
    data = query_all_weather()
    if not data:
        raise BusinessException("City not found", 404)

    return data

def get_city_weather_service(city):
    data = query_by_city(city)

    if not data:     #把异常处理抛在这里 就不用反复写了
        raise BusinessException("City not found", 404)

    return data

def get_latest_city_weather_service(city):
    data = query_latest(city)

    if not data:
        raise BusinessException("City not found", 404)

    return data

#目前其功能只是转发 未来可以做数据清洗 格式转换 权限判断什么的