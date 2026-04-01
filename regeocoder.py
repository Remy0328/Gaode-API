"""
逆地理编码模块
经纬度 → 地址

API: https://lbs.amap.com/api/webservice/guide/api/georegeo
URL: https://restapi.amap.com/v3/geocode/regeo?parameters
"""

import time
import requests
from typing import Optional, Dict, Any


class ReGeocoder:
    """
    高德地图逆地理编码器
    将经纬度坐标转换为结构化地址
    """
    
    API_URL = "https://restapi.amap.com/v3/geocode/regeo"
    
    def __init__(self, key: str, timeout: int = 30, retry: int = 3):
        self.key = key
        self.timeout = timeout
        self.retry = retry
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        })
    
    def geocode(self, location: str, extensions: str = "base") -> Optional[Dict[str, Any]]:
        """
        经纬度转地址
        
        Args:
            location: 经纬度坐标 "经度,纬度"，如 "116.480881,39.989410"
            extensions: 返回结果控制
                - "base": 返回基本地址信息
                - "all": 返回基本地址信息、附近POI、道路信息等
        
        Returns:
            成功返回:
            {
                "formatted_address": "北京市朝阳区阜通东大街6号",
                "addressComponent": {
                    "country": "中国",
                    "province": "北京市",
                    "city": "朝阳区",
                    "citycode": "010",
                    "district": "朝阳区",
                    "adcode": "110105",
                    "township": "望京街道",
                    "towncode": "110105037000",
                    "streetNumber": {
                        "street": "阜通东大街",
                        "number": "6号",
                        "location": "116.480881,39.989410",
                        "direction": "北",
                        "distance": "0"
                    },
                    "neighborhood": {...},
                    "building": {...}
                },
                "roads": [...],        # extensions=all 时返回
                "roadinters": [...],   # extensions=all 时返回
                "pois": [...],         # extensions=all 时返回
                "aois": [...]          # extensions=all 时返回
            }
            失败返回 None
        """
        params = {
            "key": self.key,
            "location": location,
            "extensions": extensions,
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
                
                # status == "1" 表示成功
                if data.get("status") == "1" and "regeocode" in data:
                    return data["regeocode"]
                else:
                    info = data.get("info", "未知错误")
                    print(f"逆地理编码失败: {info}")
                    return None
                    
            except requests.RequestException as e:
                if attempt < self.retry - 1:
                    time.sleep(1 * (attempt + 1))
                else:
                    print(f"网络请求失败: {e}")
                    return None
        
        return None
    
    def get_address(self, location: str) -> Optional[str]:
        """
        获取地址字符串
        
        Args:
            location: 经纬度坐标 "lon,lat"
        
        Returns:
            地址字符串，失败返回 None
        """
        result = self.geocode(location, "base")
        
        if result:
            return result.get("formatted_address")
        
        return None
    
    def get_address_component(self, location: str) -> Optional[Dict[str, Any]]:
        """
        获取地址组件信息
        
        Args:
            location: 经纬度坐标 "lon,lat"
        
        Returns:
            地址组件字典，失败返回 None
        """
        result = self.geocode(location, "base")
        
        if result:
            return result.get("addressComponent", {})
        
        return None
    
    def get_nearby_pois(self, location: str, radius: int = 1000, poitype: str = None) -> Optional[Dict[str, Any]]:
        """
        获取附近POI信息
        
        Args:
            location: 经纬度坐标 "lon,lat"
            radius: 搜索半径(米)，范围 0~3000
            poitype: POI类型，如 "餐饮服务|风景名胜"
        
        Returns:
            包含POI信息的结果，失败返回 None
        """
        params = {
            "key": self.key,
            "location": location,
            "extensions": "all",
            "radius": str(radius),
        }
        
        if poitype:
            params["poitype"] = poitype
        
        for attempt in range(self.retry):
            try:
                response = self.session.get(
                    self.API_URL,
                    params=params,
                    timeout=self.timeout
                )
                response.raise_for_status()
                data = response.json()
                
                if data.get("status") == "1" and "regeocode" in data:
                    return data["regeocode"]
                else:
                    return None
                    
            except requests.RequestException as e:
                if attempt < self.retry - 1:
                    time.sleep(1 * (attempt + 1))
                else:
                    return None
        
        return None
    
    def test(self, location: str, extensions: str = "base") -> Optional[Dict[str, Any]]:
        """
        测试逆地理编码功能
        
        Args:
            location: 经纬度坐标 "lon,lat"
            extensions: 返回结果控制
        
        Example:
            >>> regeocoder = ReGeocoder("你的API密钥")
            >>> regeocoder.test("116.480881,39.989410")
        """
        print(f"\n{'='*60}")
        print(f"逆地理编码测试")
        print(f"{'='*60}")
        print(f"输入坐标: {location}")
        print(f"扩展信息: {extensions}")
        print("-" * 60)
        
        result = self.geocode(location, extensions)
        
        if result:
            print("✅ 查询成功！")
            print(f"  formatted_address: {result.get('formatted_address')}")
            
            addr = result.get("addressComponent", {})
            print(f"  country  : {addr.get('country')}")
            print(f"  province : {addr.get('province')}")
            print(f"  city     : {addr.get('city')}")
            print(f"  district : {addr.get('district')}")
            print(f"  adcode   : {addr.get('adcode')}")
            print(f"  township : {addr.get('township')}")
            
            street = addr.get("streetNumber", {})
            if street:
                print(f"  street   : {street.get('street')}")
                print(f"  number   : {street.get('number')}")
            
            if extensions == "all":
                pois = result.get("pois", [])
                print(f"  附近POI数量: {len(pois)}")
                if pois:
                    print(f"  前3个POI:")
                    for i, poi in enumerate(pois[:3], 1):
                        print(f"    {i}. {poi.get('name')} ({poi.get('type')})")
        else:
            print("❌ 查询失败，请检查坐标或API密钥")
        
        print(f"{'='*60}\n")
        return result
