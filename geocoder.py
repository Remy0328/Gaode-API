"""
地理编码模块
地址 → 经纬度

API: https://lbs.amap.com/api/webservice/guide/api/georegeo
URL: https://restapi.amap.com/v3/geocode/geo?parameters
"""

import time
import requests
from typing import Optional, Dict, Any, List, Tuple


class Geocoder:
    """
    高德地图地理编码器
    将结构化地址转换为经纬度坐标
    """
    
    API_URL = "https://restapi.amap.com/v3/geocode/geo"
    
    def __init__(self, key: str, timeout: int = 30, retry: int = 3):
        self.key = key
        self.timeout = timeout
        self.retry = retry
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        })
    
    def geocode(self, address: str, city: str = None) -> Optional[Dict[str, Any]]:
        """
        地址转经纬度
        
        Args:
            address: 结构化地址，如 "北京市朝阳区阜通东大街6号"
            city: 指定城市，可选 (城市中文/cinycode/adcode)
        
        Returns:
            成功返回:
            {
                "province": "北京市",      # 省份
                "city": "北京市",          # 城市
                "citycode": "010",        # 城市编码
                "district": "朝阳区",     # 区
                "adcode": "110105",       # 区域编码
                "street": "阜通东大街",   # 街道
                "number": "6号",          # 门牌
                "location": "116.480881,39.989410",  # 经纬度
                "level": "门牌号"         # 匹配级别
            }
            失败返回 None
        """
        params = {
            "key": self.key,
            "address": address,
        }
        
        if city:
            params["city"] = city
        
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
                if data.get("status") == "1" and int(data.get("count", 0)) > 0:
                    geocodes = data.get("geocodes", [])
                    if geocodes:
                        return geocodes[0]
                    return None
                else:
                    info = data.get("info", "未知错误")
                    print(f"地理编码失败: {info}")
                    return None
                    
            except requests.RequestException as e:
                if attempt < self.retry - 1:
                    time.sleep(1 * (attempt + 1))
                else:
                    print(f"网络请求失败: {e}")
                    return None
        
        return None
    
    def get_location(self, address: str, city: str = None) -> Optional[Tuple[str, str]]:
        """
        获取位置的经纬度坐标元组
        
        Args:
            address: 地址
            city: 指定城市
        
        Returns:
            成功返回 (lon, lat) 元组，失败返回 None
        """
        result = self.geocode(address, city)
        
        if result and "location" in result:
            return tuple(result["location"].split(","))
        
        return None
    
    def geocode_batch(self, addresses: List[str], city: str = None) -> List[Dict[str, Any]]:
        """
        批量地理编码
        
        Args:
            addresses: 地址列表
            city: 指定城市
        
        Returns:
            结果列表
        """
        results = []
        
        for i, addr in enumerate(addresses, 1):
            print(f"[{i}/{len(addresses)}] 正在编码: {addr}")
            
            result = self.geocode(addr, city)
            
            if result:
                results.append({
                    "input": addr,
                    "success": True,
                    "location": result.get("location"),
                    "province": result.get("province"),
                    "city": result.get("city"),
                    "district": result.get("district"),
                    "level": result.get("level"),
                })
                print(f"  ✅ {result.get('location')}")
            else:
                results.append({
                    "input": addr,
                    "success": False,
                    "location": None,
                })
                print(f"  ❌ 编码失败")
            
            if i < len(addresses):
                time.sleep(0.3)
        
        return results
    
    def test(self, address: str, city: str = None) -> Optional[Dict[str, Any]]:
        """
        测试地理编码功能
        
        Args:
            address: 要测试的地址
            city: 指定城市
        
        Example:
            >>> geocoder = Geocoder("你的API密钥")
            >>> geocoder.test("北京市朝阳区阜通东大街6号")
        """
        print(f"\n{'='*60}")
        print(f"地理编码测试")
        print(f"{'='*60}")
        print(f"输入地址: {address}")
        print("-" * 60)
        
        result = self.geocode(address, city)
        
        if result:
            print("✅ 查询成功！")
            print(f"  location : {result.get('location')}  # 经度,纬度")
            print(f"  province : {result.get('province')}  # 省份")
            print(f"  city     : {result.get('city')}  # 城市")
            print(f"  district : {result.get('district')}  # 区/县")
            print(f"  adcode   : {result.get('adcode')}  # 区域编码")
            print(f"  street   : {result.get('street')}  # 街道")
            print(f"  number   : {result.get('number')}  # 门牌号")
            print(f"  level    : {result.get('level')}  # 匹配级别")
        else:
            print("❌ 查询失败，请检查地址或API密钥")
        
        print(f"{'='*60}\n")
        return result
