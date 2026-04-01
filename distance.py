"""
距离测量模块

API: https://lbs.amap.com/api/webservice/guide/api/direction
URL: https://restapi.amap.com/v3/distance?parameters
"""

import time
import requests
from typing import Optional, Dict, Any, List


class Distance:
    """
    高德地图距离测量服务
    
    支持直线距离、驾车距离、步行距离计算
    """
    
    API_URL = "https://restapi.amap.com/v3/distance"
    
    # 距离类型
    TYPE_STRAIGHT = "0"   # 直线距离
    TYPE_DRIVING = "1"    # 驾车导航距离
    TYPE_WALKING = "3"    # 步行规划距离
    
    def __init__(self, key: str, timeout: int = 30, retry: int = 3):
        self.key = key
        self.timeout = timeout
        self.retry = retry
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        })
    
    def measure(
        self,
        origins: List[str],
        destination: str,
        type: str = "1",
    ) -> Optional[Dict[str, Any]]:
        """
        距离测量
        
        Args:
            origins: 起点坐标列表 ["lon,lat", ...]，最多100个
            destination: 终点坐标 "lon,lat"
            type: 距离类型
                "0": 直线距离
                "1": 驾车导航距离
                "3": 步行规划距离
        
        Returns:
            距离测量结果
        """
        # 最多支持100个起点
        origins = origins[:100]
        
        params = {
            "key": self.key,
            "origins": "|".join(origins),
            "destination": destination,
            "type": type,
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
                    print(f"距离测量失败: {info}")
                    return data
                    
            except requests.RequestException as e:
                if attempt < self.retry - 1:
                    time.sleep(1 * (attempt + 1))
                else:
                    print(f"网络请求失败: {e}")
                    return None
        
        return None
    
    def measure_straight(self, origins: List[str], destination: str) -> Optional[dict]:
        """直线距离测量"""
        return self.measure(origins, destination, self.TYPE_STRAIGHT)
    
    def measure_driving(self, origins: List[str], destination: str) -> Optional[dict]:
        """驾车距离测量"""
        return self.measure(origins, destination, self.TYPE_DRIVING)
    
    def measure_walking(self, origins: List[str], destination: str) -> Optional[dict]:
        """步行距离测量"""
        return self.measure(origins, destination, self.TYPE_WALKING)
    
    def test(self, origins: List[str], destination: str, type: str = "1") -> Optional[dict]:
        """
        测试距离测量
        """
        type_names = {
            "0": "直线距离",
            "1": "驾车距离",
            "3": "步行距离",
        }
        
        print(f"\n{'='*60}")
        print(f"距离测量测试")
        print(f"{'='*60}")
        print(f"起点: {origins}")
        print(f"终点: {destination}")
        print(f"类型: {type_names.get(type, type)}")
        print("-" * 60)
        
        result = self.measure(origins, destination, type)
        
        if result and "results" in result:
            print(f"✅ 测量成功！")
            for i, r in enumerate(result["results"]):
                print(f"  [{i+1}] 起点 {r.get('origin')} -> 终点")
                print(f"      距离: {r.get('distance')} 米")
                if r.get('duration'):
                    print(f"      时间: {int(r.get('duration', 0) / 60)} 分钟")
        else:
            print("❌ 测量失败")
        
        print(f"{'='*60}\n")
        return result
