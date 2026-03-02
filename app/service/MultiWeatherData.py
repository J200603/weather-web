import time
from app.config import API_KEY, CITIES, SAVE_DIR, LANGUAGE, UNIT, TIMEOUT
from app.service.WeatherData import WeatherCollector

class MultiWeatherColletor:
    def __init__(self):
        self.collectors=[]
        self.results=[]
    
    def create_collectors(self):
        """根据配置文件创建城市收集器"""
        print(f"🗺️  准备收集 {len(CITIES)} 个城市的天气数据")
        
        for city_info in CITIES:
            collector = WeatherCollector(
                api_key=API_KEY,
                city_name=city_info["name"],
                city_code=city_info["code"],
                save_dir=SAVE_DIR
            )
            self.collectors.append(collector)
            print(f"  ✓ 已创建 {city_info['name']} 收集器")
        return True
    
    # def collect_all(self,delay=1):
    #     for i, collector in enumerate(self.collectors):
    #             self.parse
    #             self.results.append(collector.weather_info)
        
    #     return True
    
    def display_all(self):
        
        for i, collector in enumerate(self.collectors):
            collector.run()
            
            
        return True
    

    def collect_results_to_dict(self):
        self.results=[c.to_dict for c in self.collectors]

    
    def run(self):
        print("函数被调用")
        self.create_collectors()
        self.results=[]
        for collector in self.collectors:
            if collector.run():
                self.results.append(collector.weather_info)

        print(f"\n🎉 程序执行完成！")
        return self.results

if __name__ == "__main__":
    # 创建并运行应用
    app = MultiWeatherColletor()
    app.run()