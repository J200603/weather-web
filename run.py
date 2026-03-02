from app import create_app
app=create_app()
from scheduler.scheduler import WeatherScheduler

from app.tasks.tasks import collect_weather_task

if __name__ == "__main__":
    scheduler=WeatherScheduler()
    scheduler.add_interval_job(
collect_weather_task,
1,
job_name="interval_weather_collect_"
)
    
    scheduler.start(background=True)
    app.run(debug=False,use_reloader=False,host="0,0,0,0")  #这个地方 关于线程 还是需要再了解一下

