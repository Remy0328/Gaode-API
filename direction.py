"""
路径规划模块
步行/公交/驾车/骑行路线规划

API: https://lbs.amap.com/api/webservice/guide/api/direction
"""

import time
import requests
from typing import Optional, Dict, Any, List


class Direction:
    """
    高德地图路径规划服务
    
    支持:
    - 步行路线规划
    - 公交路线规划
    - 驾车路线规划
    - 骑行路线规划
    """
    
    # API URLs
    WALKING_URL = "https://restapi.amap.com/v3/direction/walking"
    TRANSIT_URL = "https://restapi.amap.com/v3/direction/transit/integrated"
    DRIVING_URL = "https://restapi.amap.com/v3/direction/driving"
    BICYCLING_URL = "https://restapi.amap.com/v4/direction/bicycling"
    
    def __init__(self, key: str, timeout: int = 30, retry: int = 3):
        self.key = key
        self.timeout = timeout
        self.retry = retry
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        })
    
    def walking(self, origin: str, destination: str) -> Optional[Dict[str, Any]]:
        """
        步行路线规划
        
        Args:
            origin: 起点坐标 "lon,lat"
            destination: 终点坐标 "lon,lat"
        
        Returns:
            步行路线结果
        """
        params = {
            "key": self.key,
            "origin": origin,
            "destination": destination,
        }
        
        for attempt in range(self.retry):
            try:
                response = self.session.get(
                    self.WALKING_URL,
                    params=params,
                    timeout=self.timeout
                )
                response.raise_for_status()
                data = response.json()
                
                if data.get("status") == "1":
                    return data
                else:
                    info = data.get("info", "未知错误")
                    print(f"步行路线规划失败: {info}")
                    return data
                    
            except requests.RequestException as e:
                if attempt < self.retry - 1:
                    time.sleep(1 * (attempt + 1))
                else:
                    print(f"网络请求失败: {e}")
                    return None
        
        return None
    
    def transit(
        self,
        origin: str,
        destination: str,
        city: str,
        strategy: int = 0,
        extensions: str = "base",
        nightflag: int = 0,
    ) -> Optional[Dict[str, Any]]:
        """
        公交路线规划
        
        Args:
            origin: 起点坐标 "lon,lat"
            destination: 终点坐标 "lon,lat"
            city: 起点城市
            strategy: 换乘策略
                0: 最快捷模式
                1: 最经济模式
                2: 最少换乘模式
                3: 最少步行模式
                5: 不乘地铁模式
            extensions: 返回结果详略 "base"/"all"
            nightflag: 是否计算夜班车 0/1
        
        Returns:
            公交路线结果
        """
        params = {
            "key": self.key,
            "origin": origin,
            "destination": destination,
            "city": city,
            "strategy": str(strategy),
            "extensions": extensions,
            "nightflag": str(nightflag),
        }
        
        for attempt in range(self.retry):
            try:
                response = self.session.get(
                    self.TRANSIT_URL,
                    params=params,
                    timeout=self.timeout
                )
                response.raise_for_status()
                data = response.json()
                
                if data.get("status") == "1":
                    return data
                else:
                    info = data.get("info", "未知错误")
                    print(f"公交路线规划失败: {info}")
                    return data
                    
            except requests.RequestException as e:
                if attempt < self.retry - 1:
                    time.sleep(1 * (attempt + 1))
                else:
                    print(f"网络请求失败: {e}")
                    return None
        
        return None
    
    def driving(
        self,
        origin: str,
        destination: str,
        strategy: int = 0,
        extensions: str = "base",
        waypoints: str = None,
        province: str = None,
        number: str = None,
        cartype: int = 0,
        ferry: int = 0,
    ) -> Optional[Dict[str, Any]]:
        """
        驾车路线规划
        
        Args:
            origin: 起点坐标 "lon,lat"
            destination: 终点坐标 "lon,lat"
            strategy: 导航策略 (0-20)
                10: 躲避拥堵
                11: 返回3个结果
                12: 考虑路况
                13: 不走高速
                14: 避免收费
                15: 躲避拥堵&不走高速
                16: 不走高速&避免收费
                17: 躲避拥堵&避免收费
                18: 躲避拥堵&避免收费&不走高速
                19: 高速优先
                20: 躲避拥堵&高速优先
                0: 速度优先
                1: 费用优先
                2: 常规最快
            extensions: 返回结果控制 "base"/"all"
            waypoints: 途经点 "lon,lat;lon,lat;..."
            province: 车牌省份，如 "京"
            number: 车牌号，如 "NH1N11"
            cartype: 车辆类型 0:普通车 1:纯电动 2:插电混动
            ferry: 是否使用轮渡 0:使用 1:不使用
        
        Returns:
            驾车路线结果
        """
        params = {
            "key": self.key,
            "origin": origin,
            "destination": destination,
            "strategy": str(strategy),
            "extensions": extensions,
            "cartype": str(cartype),
            "ferry": str(ferry),
        }
        
        if waypoints:
            params["waypoints"] = waypoints
        
        if province:
            params["province"] = province
        
        if number:
            params["number"] = number
        
        for attempt in range(self.retry):
            try:
                response = self.session.get(
                    self.DRIVING_URL,
                    params=params,
                    timeout=self.timeout
                )
                response.raise_for_status()
                data = response.json()
                
                if data.get("status") == "1":
                    return data
                else:
                    info = data.get("info", "未知错误")
                    print(f"驾车路线规划失败: {info}")
                    return data
                    
            except requests.RequestException as e:
                if attempt < self.retry - 1:
                    time.sleep(1 * (attempt + 1))
                else:
                    print(f"网络请求失败: {e}")
                    return None
        
        return None
    
    def bicycling(self, origin: str, destination: str) -> Optional[Dict[str, Any]]:
        """
        骑行路线规划
        
        Args:
            origin: 起点坐标 "lon,lat"
            destination: 终点坐标 "lon,lat"
        
        Returns:
            骑行路线结果
        """
        params = {
            "key": self.key,
            "origin": origin,
            "destination": destination,
        }
        
        for attempt in range(self.retry):
            try:
                response = self.session.get(
                    self.BICYCLING_URL,
                    params=params,
                    timeout=self.timeout
                )
                response.raise_for_status()
                data = response.json()
                
                # v4 API 使用 errcode
                if data.get("errcode") == 0:
                    return data.get("data")
                else:
                    errmsg = data.get("errmsg", "未知错误")
                    print(f"骑行路线规划失败: {errmsg}")
                    return data
                    
            except requests.RequestException as e:
                if attempt < self.retry - 1:
                    time.sleep(1 * (attempt + 1))
                else:
                    print(f"网络请求失败: {e}")
                    return None
        
        return None
    
    def get_walking_summary(self, result: dict) -> Optional[Dict[str, Any]]:
        """
        获取步行路线摘要
        
        Args:
            result: 步行路线结果
        
        Returns:
            路线摘要信息
        """
        if not result or "route" not in result:
            return None
        
        route = result["route"]
        paths = route.get("paths", [])
        
        if paths:
            path = paths[0]
            return {
                "distance": path.get("distance"),  # 米
                "duration": path.get("duration"),  # 秒
            }
        
        return None
    
    def get_driving_summary(self, result: dict) -> Optional[Dict[str, Any]]:
        """
        获取驾车路线摘要
        
        Args:
            result: 驾车路线结果
        
        Returns:
            路线摘要信息
        """
        if not result or "route" not in result:
            return None
        
        route = result["route"]
        paths = route.get("paths", [])
        
        if paths:
            path = paths[0]
            return {
                "distance": path.get("distance"),  # 米
                "duration": path.get("duration"),  # 秒
                "strategy": path.get("strategy"),
                "tolls": path.get("tolls"),  # 元
                "toll_distance": path.get("toll_distance"),  # 米
                "restriction": path.get("restriction"),  # 限行结果
            }
        
        return None
    
    def test_walking(self, origin: str, destination: str) -> Optional[dict]:
        """
        测试步行路线规划
        """
        print(f"\n{'='*60}")
        print(f"步行路线规划测试")
        print(f"{'='*60}")
        print(f"起点: {origin}")
        print(f"终点: {destination}")
        print("-" * 60)
        
        result = self.walking(origin, destination)
        
        if result:
            summary = self.get_walking_summary(result)
            if summary:
                print(f"✅ 路线规划成功！")
                print(f"  距离: {summary.get('distance')} 米")
                print(f"  预计: {int(summary.get('duration', 0) / 60)} 分钟")
            else:
                print("❌ 未找到路线")
        else:
            print("❌ 路线规划失败")
        
        print(f"{'='*60}\n")
        return result
    
    def test_driving(
        self,
        origin: str,
        destination: str,
        strategy: int = 10,
    ) -> Optional[dict]:
        """
        测试驾车路线规划
        """
        print(f"\n{'='*60}")
        print(f"驾车路线规划测试")
        print(f"{'='*60}")
        print(f"起点: {origin}")
        print(f"终点: {destination}")
        print(f"策略: {strategy}")
        print("-" * 60)
        
        result = self.driving(origin, destination, strategy=strategy, extensions="all")
        
        if result:
            summary = self.get_driving_summary(result)
            if summary:
                print(f"✅ 路线规划成功！")
                print(f"  距离: {summary.get('distance')} 米 ({int(summary.get('distance', 0) / 1000)}公里)")
                print(f"  预计: {int(summary.get('duration', 0) / 60)} 分钟")
                if summary.get('tolls'):
                    print(f"  费用: {summary.get('tolls')} 元")
                if summary.get('restriction') == 0:
                    print(f"  限行: 无")
                else:
                    print(f"  限行: 有")
            else:
                print("❌ 未找到路线")
        else:
            print("❌ 路线规划失败")
        
        print(f"{'='*60}\n")
        return result
