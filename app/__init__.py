from flask import Flask,jsonify
from app.exceptions import BusinessException
def create_app():
    app = Flask(__name__)

    from app.config import Config
    app.config.from_object(Config)

    from app.api.weather_api import weather_bp
    app.register_blueprint(weather_bp)

    # ✅ 全局404
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            "code": 404,
            "message": "Resource not found",
            "data": None
        }), 404

    # ✅ 全局500
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({
            "code": 500,
            "message": "Internal server error",
            "data": None
        }), 500

    
    @app.errorhandler(BusinessException)
    def handle_business_exception(error):
        return jsonify({
            "code": error.code,
            "message": error.message,
            "data": None
        }), error.code
    

    return app