"""
坐标转换模块
GPS/百度/地图坐标互相转换

API: https://lbs.amap.com/api/webservice/guide/api/convert
URL: https://restapi.amap.com/v3/assistant/coordinate/convert?parameters
"""

import time
import requests
from typing import Optional, Dict, Any, List


class Convert:
    """
    高德地图坐标转换服务
    
    支持 GPS / 百度坐标 / 地图坐标 之间的转换
    """
    
    API_URL = "https://restapi.amap.com/v3/assistant/coordinate/convert"
    
    # 坐标类型
    COORDSYS_GPS = "gps"          # GPS设备采集的坐标
    COORDSYS_MAPBAR = "mapbar"    # 地图吧坐标
    COORDSYS_51 = "51"            # 51地图坐标
    COORDSYS_NORMAL = "normal"    # 坐标未标注
    COORDSYS_GCJ602 = "gcj602"    # 高德地图坐标(国测局坐标)
    COORDSYS_GCJ03 = "gcj03"      # 高德地图坐标(火星坐标)
    COORDSYS_BD09 = "bd09"        # 百度坐标
    
    def __init__(self, key: str, timeout: int = 30, retry: int = 3):
        self.key = key
        self.timeout = timeout
        self.retry = retry
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        })
    
    def convert(self, locations: str, coordsys: str = "gps") -> Optional[Dict[str, Any]]:
        """
        坐标转换
        
        Args:
            locations: 坐标点，多个用 ";" 分隔
                     格式: "lon1,lat1;lon2,lat2;..."
            coordsys: 原始坐标类型
                "gps": GPS设备采集的坐标
                "mapbar": 地图吧坐标
                "51": 51地图坐标
                "normal": 坐标未标注
                "gcj602": 高德地图坐标(国测局坐标)
                "bd09": 百度坐标
        
        Returns:
            转换后的坐标结果
            {
                "status": "1",
                "info": "ok",
                "locations": "116.480881,39.989410;116.480882,39.989411"
            }
        """
        params = {
            "key": self.key,
            "locations": locations,
            "coordsys": coordsys,
        }
        
        for attempt in range(self.retry):
            try:
                response = self.session.get(
                    self.API_URL,
                    params=params,
                    timeout=self.timeout
                )
                response.raise_for_status()
                data = response.json()
                
                if data.get("status") == "1":
                    return data
                else:
                    info = data.get("info", "未知错误")
                    print(f"坐标转换失败: {info}")
                    return data
                    
            except requests.RequestException as e:
                if attempt < self.retry - 1:
                    time.sleep(1 * (attempt + 1))
                else:
                    print(f"网络请求失败: {e}")
                    return None
        
        return None
    
    def gps_to_gaode(self, locations: str) -> Optional[Dict[str, Any]]:
        """
        GPS坐标转高德坐标
        
        Args:
            locations: GPS坐标 "lon,lat;lon,lat;..."
        """
        return self.convert(locations, self.COORDSYS_GPS)
    
    def bd09_to_gaode(self, locations: str) -> Optional[Dict[str, Any]]:
        """
        百度坐标转高德坐标
        
        Args:
            locations: 百度坐标 "lon,lat;lon,lat;..."
        """
        return self.convert(locations, self.COORDSYS_BD09)
    
    def test(self, locations: str, coordsys: str = "gps") -> Optional[dict]:
        """
        测试坐标转换
        """
        print(f"\n{'='*60}")
        print(f"坐标转换测试")
        print(f"{'='*60}")
        print(f"原始坐标: {locations}")
        print(f"坐标类型: {coordsys}")
        print("-" * 60)
        
        result = self.convert(locations, coordsys)
        
        if result:
            print(f"✅ 转换成功！")
            print(f"  转换后: {result.get('locations')}")
            print(f"  数目: {result.get('count')} 个坐标点")
        else:
            print("❌ 转换失败")
        
        print(f"{'='*60}\n")
        return result
