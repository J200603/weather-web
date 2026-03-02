from flask import Blueprint, jsonify,abort
from app.service.weather_service import get_all_weather_service,get_city_weather_service,get_latest_city_weather_service

weather_bp = Blueprint("weather", __name__)


@weather_bp.route("/weather/<city>/history", methods=["GET"])
def get_city_weather(city):
    data = get_city_weather_service(city)

    # if not data:
    #     abort(404)      可以全局统一配置异常处理 不需要一个个写接口的异常

    return jsonify({
        "code":200,
        "status": "success",
        "data": data
    })

@weather_bp.route("/weather/<city>/latest", methods=["GET"])
def get_latest_city_weather(city):
    data = get_latest_city_weather_service(city)

    # if not data:
    #     abort(404)

    return jsonify({
        "code":200,
        "status": "success",
        "data": data
    })