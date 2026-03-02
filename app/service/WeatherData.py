import requests
import json
import csv
from datetime import datetime
import os
import schedule
class WeatherCollector:
    def __init__(self,api_key, city_name, city_code, save_dir="weather_data"):   #这相当于一个初始化数据集 第四个参数是目录名称
        self.api_key=api_key
        self.city_name=city_name
        self.city_code=city_code
        self.save_dir=save_dir
        
        self.raw_data = None      
        self.weather_info = None 
        self.fetch_time = None    #数据获取时间
        self.weather_condition=None
        
        # API配置（硬编码在类中，也可以移到配置文件）
        self.base_url = "https://api.seniverse.com/v3/weather/now.json"
        self.language = "zh-Hans"
        self.unit = "c"

        self._create_save_dir()   
    def _create_save_dir(self):
        """创建数据保存目录（私有方法）"""
        if not os.path.exists(self.save_dir):
            os.makedirs(self.save_dir)
            print(f"📁 创建数据目录：{self.save_dir}")

    def fetch(self):
        print(f"📡 正在获取 {self.city_name} 的天气数据...")
        
        params={                          #用于get方法中 url查询字符串 参数传递
            'key':self.api_key,
            'location':self.city_code,
            'language':self.language,
            'unit':self.unit
                }
        
      
        try:
            response=requests.get(self.base_url,params,timeout=10)   #get方法获得的相当于一个数据包 必须使用具体方法得到具体不同的数据
            if response.status_code == 200:
                print("✅ 请求成功！")
                self.raw_data=response.json()
                self.fetch_time = datetime.now()
                return True
            else:
                print(f"❌ 请求失败，状态码：{response.status_code}")
                print(f"错误信息：{response.text}")
                return False
    
        except  requests.exceptions.Timeout:
            print("❌ 请求超时，请检查网络连接")
            return False
        except requests.exceptions.ConnectionError:
            print("❌ 网络连接错误")
            return False
        except Exception as e:
            print(f"❌ 发生未知错误：{e}")
            return False

    def parse(self):
        if not self.raw_data :
            print('传入数据为空，请重试尝试')
            return None
        try:
            if 'results' not in self.raw_data:
                print('数据中没有找到results字段 请重试')
                return None
            
            results = self.raw_data['results']
            if not isinstance(results, list) or len(results) == 0:
                print("❌ 数据格式错误：'results'为空或不是列表")
                return None
            first_result = results[0]

            city_name = first_result.get('location', {}).get('name', '未知城市') # get方法获取列表数据可以选择有该键输出值 没数据输出可以自定义
            temperature = first_result.get('now', {}).get('temperature', '未知') # 方括号只能有数据输入没数据报错
            weather_condition = first_result.get('now', {}).get('text', '未知')
            update_time = first_result.get('last_update', '未知时间')
            
            # 构建最终数据字典
            weather_info = {
                '城市': city_name,
                '实时气温': temperature + '°C',  
                '天气状况': weather_condition,
                '记录时间': update_time,
                '数据来源': '心知天气'
            }
            self.weather_info=weather_info
            self.weather_condition=weather_info['天气状况']
            print("✅ 数据解析成功")
            return self.weather_info
            
        except Exception as e:
            print(f"❌ 提取数据时发生错误：{e}")
            return None
        
    def get_advice(self):
        weather_condition=self.weather_condition
        advice_dict = {
                '晴': '🌞 天气晴朗，适合户外活动，请注意防晒',
                '多云': '⛅ 多云天气，温度适宜，适合外出',
                '阴': '☁️ 阴天，请注意保暖，可能会下雨',
                '雨': '🌧️ 雨天，请记得带伞，注意路面湿滑',
                '小雨': '🌧️ 小雨绵绵，建议携带雨具',
                '中雨': '🌧️ 中雨天气，出行请注意安全',
                '大雨': '🌧️ 大雨滂沱，尽量减少外出',
                '雷阵雨': '⛈️ 雷阵雨天气，注意防雷防雨',
                '雪': '❄️ 下雪啦！注意保暖，小心路滑',
                '雾': '🌫️ 有雾，能见度较低，出行请注意安全',
                '霾': '😷 有霾，空气质量较差，建议戴口罩'
            }
            
            # 查找建议，如果找不到则使用默认建议
        self.advice = advice_dict.get(weather_condition, f'当前天气：{weather_condition}，请根据实际情况安排活动')
          
        return self.advice
    
    def save_to_json(self, filename=None):

        """保存数据到JSON文件"""
        if not self.weather_info:
            print("❌ 没有数据可保存")
            return False
        
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"{self.save_dir}/{self.city_name}_天气_{timestamp}.json"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.weather_info, f, ensure_ascii=False, indent=2)
            print(f"✅ JSON数据已保存：{filename}")
            return True
        except Exception as e:
            print(f"❌ 保存JSON失败：{e}")
            return False
        
    def save_to_txt(self, filename=None):
        """保存数据到文本文件"""
        if not self.weather_info:
            print("❌ 没有数据可保存")
            return False
        
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"{self.save_dir}/{self.city_name}_天气_{timestamp}.txt"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("="*60 + "\n")
                f.write(f"{self.weather_info['城市']} 天气数据\n")
                f.write("="*60 + "\n\n")
                
                for key, value in self.weather_info.items():
                    f.write(f"{key}: {value}\n")
                
                f.write("\n" + "="*60 + "\n")
            
            print(f"✅ 文本数据已保存：{filename}")
            return True
        except Exception as e:
            print(f"❌ 保存文本文件失败：{e}")
            return False
    
    def display(self):
        """
        显示天气信息
        """
        if not self.weather_info:
            print("❌ 没有可显示的天气信息")
            return None
        
        print("\n" + "="*50)
        print(f"🌤️  {self.weather_info['城市']} 实时天气")
        print("="*50)
        
        for key, value in self.weather_info.items():
            print(f"  {key}: {value}")
        
        print("="*50)
        return True
    
    def to_dict(self):
        return{
            "city":self.city_name,
            "code":self.city_code,
            "weather":self.weather_info,
            "fetch_time":self.fetch_time

        }
        




    def run(self):
        """
        运行完整的数据收集流程
        返回：是否成功
        """
        print("="*60)
        print(f"🏙️  开始收集 {self.city_name} 天气数据")
        print("="*60)
        
        # 1. 获取数据
        if not self.fetch():   # 先执行fetch 如果fetch失败再怎么怎么样
            print("\n❌ 数据获取失败，流程终止")
            return False
        
        # 2. 解析数据
        if not self.parse():
            print("\n❌ 数据解析失败，流程终止")
            return False
        
        # 3. 显示数据
        self.display()
        
        # 4. 显示建议
        advice = self.get_advice()
        print(f"\n💡 生活建议：{advice}")
        
        # 5. 保存数据
        print("\n💾 正在保存数据...")
        self.save_to_json()
        self.save_to_txt()
        
        print("\n" + "="*60)
        print(f"🎉 {self.city_name} 天气数据收集完成！")
        print("="*60)
        
        return True
   






if __name__ == "__main__":
    # 1. 创建收集器对象
    collector = WeatherCollector(
        api_key="SA5eXx4-MdJDBTjnU",
        city_name="常州",
        city_code="changzhou"
    )
    
    # 2. 运行完整流程
    collector.run()
        
        
    