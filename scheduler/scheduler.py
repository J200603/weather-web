import schedule
import time
import threading
from datetime import datetime
import logging

class WeatherScheduler:
    """天气数据收集调度器"""
    
    def __init__(self, name="天气数据调度器"):
        self.name = name
        self.running = False
        self.scheduler_thread = None
        self.jobs = []
        # 日志要记录事件 完成情况 上下文 不能写在核心业务逻辑里
        self.logger=logging.getLogger(self.name)    #logger 设置出日志 handler 日志输出在哪里 formatter 日志的格式   
        self.logger.setLevel(logging.INFO)   #低于info级别的日志都不要    debug info warning error critical
        if not self.logger.handlers:      #如果没有这个判断的话 那么每次初始化都会给一个日志出口 如果引用了多次这个类 就会增加很多出口导致重复打印
            handler=logging.StreamHandler()           # 打到终端 handler才负责输出 日志只负责记录下来

            file=logging.FileHandler("scheduler.log",encoding='utf-8')  #日志文件打到文件
            formatter=logging.Formatter("[%(asctime)s] [%(levelname)s] %(name)s - %(message)s")
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)
            self.logger.addHandler(file)



    def _wrap_job(self,job_func,job_info):     #闭包 这里相当于是传入一个函数 返回一个增强的函数
       
        def wrapper():
            job_name=job_info.get('name',"unknown")
            self.logger.info(f'Job[{job_name}]开始执行')
            job_info['last_run']=datetime.now()
            try:
                start=time.time()                    #记录函数工作耗时
                result=job_func()
                cost=time.time()-start
                    
                self.logger.info(f'Job[{job_name}]执行成功,耗时{cost:.2f}s')
                job_info['last_status']='success'
                return result
            except Exception as e:
                job_info['last_status']='error'
                job_info['last_error']=str(e)
                self.logger.exception(f'Job[{job_name}]执行失败')# 常用异常操作
                raise


            
        return wrapper
    
    
    def add_daily_job(self, job_func, time_str, job_name=None):
        """添加每日定时任务"""
        if not job_name:
            job_name = f"job_{len(self.jobs) + 1}"
        
        
        
        job_info = {
            'name': job_name,
            'raw_func':job_func,
            'time': time_str,
            'last_run':None,
            'last_status':'never'

        }
        wrapped_func=self._wrap_job(job_func,job_info)
        job_info['schedule']=schedule.every().day.at(time_str).do(wrapped_func),
        job_info['func']=wrapped_func

        self.jobs.append(job_info)
        self.logger.info(f"每日定时任务{job_info['name']}已设置完成")
        return job_info
    
    def add_interval_job(self, job_func, interval_minutes, job_name=None):
        """添加间隔任务"""
        if not job_name:
            job_name = f"interval_job_{len(self.jobs) + 1}"
        
        
        
        job_info = {
            'name': job_name,
            'raw_func':job_func,
            'interval': interval_minutes,
            'last_run':None,
            'last_status':'never'
        }
        wrapped_func=self._wrap_job(job_func,job_info)
        job_info['func']=wrapped_func
        job_info['schedule']=schedule.every(interval_minutes).minutes.do(wrapped_func)
        self.jobs.append(job_info)
        self.logger.info(f"间隔任务{job_info['name']}已设置完成")
        return job_info
    
    def _run_scheduler(self,background=True):
        self.logger.info('Scheduler started')    # 这里的日志主要关心 系统是否在跑 在跑什么不需要它管
        try:

            while self.running:
                schedule.run_pending()  #检查已经到了触发时间的任务
                time.sleep(1)  # 每秒检查一次

        except KeyboardInterrupt:
            self.logger.info('Scheduler stopped by user')
        except Exception:
            self.logger.exception("Scheduler crashed")
            raise
            
    
        
        
        
        
    def start(self, background=True):
        """启动调度器"""
        if self.running:
            self.logger.warning("调度器已在运行中")
            return False
        
        self.running = True
        
        if background:
            # 后台运行
            self.logger.info("调度器正在后台运行中")  #状态日志 打在状态前
            self.scheduler_thread = threading.Thread(target=self._run_scheduler)     #后台创建新的线程 执行指定方法
            self.scheduler_thread.daemon = True      #设置为守护线程 （主线程结束自动退出）
            self.scheduler_thread.start()    #启动该线程
            
        else:
            # 前台运行（阻塞）
            self.logger.info("调度器正在前台运行中")
            self._run_scheduler()
            
            return True
        

    def stop(self):
        """停止调度器"""
        self.running = False
        schedule.clear()
        self.jobs.clear()
        
        if self.scheduler_thread and self.scheduler_thread.is_alive():   #如果存在调度器线程（self.scheduler_thread）且该线程仍在运行：等待最多 2 秒让线程结束（join(timeout=2)）。
            self.scheduler_thread.join(timeout=2)
        
        self.logger.info("调度器已经停止")
        return True
    

    def get_job_status(self):
        """获取任务状态"""
        status = {
            'name': self.name,
            'running': self.running,
            'job_count': len(self.jobs),
            'jobs': []
        }
        
        for job in self.jobs:
            job_status = {
                'name': job['name'],
                'type': 'daily' if 'time' in job else 'interval',
                'schedule': job.get('time') or f"每{job.get('interval')}分钟",
                'last_run':job['last_run'] or '从未运行',
                'last_status':job['last_status']


            }
            status['jobs'].append(job_status)
        self.logger.info('任务状态已获取')
        return status
    def run_job_immediately(self, job_name):
        """立即运行指定任务"""
        for job in self.jobs:
            if job['name'] == job_name:
                self.logger.info(f"立即运行任务: {job_name}")
                job['func']()
                return True
        
        self.logger.warning(f"未找到任务: {job_name}")
        return False
    
    def remove_job(self, job_name):
        """移除任务"""
        for i, job in enumerate(self.jobs):
            if job['name'] == job_name:
                # 从schedule中移除
                schedule.clear(job_name)
                del self.jobs[i]
                self.logger.info(f"已移除任务: {job_name}")
                return True
        
        self.logger.warning(f"未找到任务: {job_name}")
        return False
    



def fetch_weather():
    print("🌤️ 正在获取天气数据...")
    time.sleep(2)  # 模拟接口耗时


def fetch_weather_with_error():
    print("⛈️ 正在获取天气数据（会失败）")
    time.sleep(1)
    raise RuntimeError("接口返回 500")


if __name__ == "__main__":
    scheduler = WeatherScheduler()

    # 间隔任务（每 1 分钟）
    scheduler.add_interval_job(
        fetch_weather,
        interval_minutes=1,
        job_name="weather_ok"
    )

    # 间隔任务（故意失败）
    scheduler.add_interval_job(
        fetch_weather_with_error,
        interval_minutes=2,
        job_name="weather_error"
    )

    scheduler.start(background=False)
