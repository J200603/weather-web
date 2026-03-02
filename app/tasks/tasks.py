from app.service.MultiWeatherData import MultiWeatherColletor
from app.dao.db import insert_weather_record
from datetime import datetime

def collect_weather_task():
    print("\n===== 开始定时采集天气 =====")

    app = MultiWeatherColletor()
    results = app.run()

    for data in results:
        insert_weather_record(
            city=data['城市'],
            temperature=data['实时气温'],
            condition=data['天气状况'],
            fetch_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            source="心知天气"
        )
    # print(f"采集的数据为:",results)
    print("===== 天气采集完成 =====\n")
    return True

if __name__ == "__main__":
    collect_weather_task()