"""
POI搜索模块
地点搜索服务 2.0

API: https://lbs.amap.com/api/webservice/guide/api/newpoisearch
URL: https://restapi.amap.com/v5/place/text?parameters
"""

import time
import requests
from typing import Optional, Dict, Any, List


class POISearch:
    """
    高德地图 POI 搜索服务 V2
    
    支持:
    - 关键字搜索
    - 周边搜索
    - 多边形搜索
    - ID搜索
    """
    
    # API URLs
    TEXT_SEARCH_URL = "https://restapi.amap.com/v5/place/text"
    AROUND_SEARCH_URL = "https://restapi.amap.com/v5/place/around"
    POLYGON_SEARCH_URL = "https://restapi.amap.com/v5/place/polygon"
    DETAIL_SEARCH_URL = "https://restapi.amap.com/v5/place/detail"
    
    def __init__(self, key: str, timeout: int = 30, retry: int = 3):
        self.key = key
        self.timeout = timeout
        self.retry = retry
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        })
    
    def text_search(
        self,
        keywords: str = None,
        types: str = None,
        city: str = None,
        city_limit: bool = False,
        show_fields: str = None,
        page_size: int = 10,
        page_num: int = 1,
    ) -> Optional[Dict[str, Any]]:
        """
        关键字搜索
        
        Args:
            keywords: 地点关键字，多个用 "|" 分隔
            types: POI类型，多个用 "|" 分隔
            city: 搜索城市 (城市名/citycode/adcode)
            city_limit: 是否严格限定在城市内搜索
            show_fields: 返回字段，如 "children,business,tel"
            page_size: 每页条数 (1-25)
            page_num: 页码 (1-100)
        
        Returns:
            搜索结果
        """
        params = {
            "key": self.key,
            "page_size": str(page_size),
            "page_num": str(page_num),
        }
        
        if keywords:
            params["keywords"] = keywords
        
        if types:
            params["types"] = types
        
        if city:
            params["region"] = city
            params["city_limit"] = "true" if city_limit else "false"
        
        if show_fields:
            params["show_fields"] = show_fields
        
        for attempt in range(self.retry):
            try:
                response = self.session.get(
                    self.TEXT_SEARCH_URL,
                    params=params,
                    timeout=self.timeout
                )
                response.raise_for_status()
                data = response.json()
                
                if data.get("status") == "1":
                    return data
                else:
                    info = data.get("info", "未知错误")
                    print(f"POI搜索失败: {info}")
                    return data
                    
            except requests.RequestException as e:
                if attempt < self.retry - 1:
                    time.sleep(1 * (attempt + 1))
                else:
                    print(f"网络请求失败: {e}")
                    return None
        
        return None
    
    def around_search(
        self,
        location: str,
        keywords: str = None,
        types: str = None,
        radius: int = 5000,
        sortrule: str = "distance",
        city: str = None,
        city_limit: bool = False,
        show_fields: str = None,
        page_size: int = 10,
        page_num: int = 1,
    ) -> Optional[Dict[str, Any]]:
        """
        周边搜索
        
        Args:
            location: 中心点坐标 "lon,lat"
            keywords: 地点关键字
            types: POI类型
            radius: 搜索半径(米)，0-50000
            sortrule: 排序规则 (distance/weight)
            city: 搜索城市
            city_limit: 是否严格限定在城市内
            show_fields: 返回字段
            page_size: 每页条数
            page_num: 页码
        """
        params = {
            "key": self.key,
            "location": location,
            "radius": str(radius),
            "sortrule": sortrule,
            "page_size": str(page_size),
            "page_num": str(page_num),
        }
        
        if keywords:
            params["keywords"] = keywords
        
        if types:
            params["types"] = types
        
        if city:
            params["region"] = city
            params["city_limit"] = "true" if city_limit else "false"
        
        if show_fields:
            params["show_fields"] = show_fields
        
        for attempt in range(self.retry):
            try:
                response = self.session.get(
                    self.AROUND_SEARCH_URL,
                    params=params,
                    timeout=self.timeout
                )
                response.raise_for_status()
                data = response.json()
                
                if data.get("status") == "1":
                    return data
                else:
                    info = data.get("info", "未知错误")
                    print(f"周边搜索失败: {info}")
                    return data
                    
            except requests.RequestException as e:
                if attempt < self.retry - 1:
                    time.sleep(1 * (attempt + 1))
                else:
                    print(f"网络请求失败: {e}")
                    return None
        
        return None
    
    def polygon_search(
        self,
        polygon: str,
        keywords: str = None,
        types: str = None,
        show_fields: str = None,
        page_size: int = 10,
        page_num: int = 1,
    ) -> Optional[Dict[str, Any]]:
        """
        多边形搜索
        
        Args:
            polygon: 多边形坐标 "x1,y1|x2,y2|x3,y3..."
            keywords: 地点关键字
            types: POI类型
            show_fields: 返回字段
            page_size: 每页条数
            page_num: 页码
        """
        params = {
            "key": self.key,
            "polygon": polygon,
            "page_size": str(page_size),
            "page_num": str(page_num),
        }
        
        if keywords:
            params["keywords"] = keywords
        
        if types:
            params["types"] = types
        
        if show_fields:
            params["show_fields"] = show_fields
        
        for attempt in range(self.retry):
            try:
                response = self.session.get(
                    self.POLYGON_SEARCH_URL,
                    params=params,
                    timeout=self.timeout
                )
                response.raise_for_status()
                data = response.json()
                
                if data.get("status") == "1":
                    return data
                else:
                    info = data.get("info", "未知错误")
                    print(f"多边形搜索失败: {info}")
                    return data
                    
            except requests.RequestException as e:
                if attempt < self.retry - 1:
                    time.sleep(1 * (attempt + 1))
                else:
                    print(f"网络请求失败: {e}")
                    return None
        
        return None
    
    def detail_search(
        self,
        id: str,
        show_fields: str = None,
    ) -> Optional[Dict[str, Any]]:
        """
        ID搜索
        
        Args:
            id: POI的ID，多个用 "|" 分隔，最多10个
            show_fields: 返回字段
        """
        params = {
            "key": self.key,
            "id": id,
        }
        
        if show_fields:
            params["show_fields"] = show_fields
        
        for attempt in range(self.retry):
            try:
                response = self.session.get(
                    self.DETAIL_SEARCH_URL,
                    params=params,
                    timeout=self.timeout
                )
                response.raise_for_status()
                data = response.json()
                
                if data.get("status") == "1":
                    return data
                else:
                    info = data.get("info", "未知错误")
                    print(f"ID搜索失败: {info}")
                    return data
                    
            except requests.RequestException as e:
                if attempt < self.retry - 1:
                    time.sleep(1 * (attempt + 1))
                else:
                    print(f"网络请求失败: {e}")
                    return None
        
        return None
    
    def get_pois(self, result: dict) -> List[Dict[str, Any]]:
        """
        从搜索结果中提取 POI 列表
        
        Args:
            result: 搜索结果
        
        Returns:
            POI 列表
        """
        if result and "pois" in result:
            return result["pois"]
        return []
    
    def test(self, keywords: str = None, types: str = None, city: str = None) -> Optional[dict]:
        """
        测试POI搜索功能
        
        Args:
            keywords: 关键字
            types: 类型
            city: 城市
        """
        print(f"\n{'='*60}")
        print(f"POI搜索测试")
        print(f"{'='*60}")
        print(f"关键字: {keywords}")
        print(f"类型: {types}")
        print(f"城市: {city}")
        print("-" * 60)
        
        result = self.text_search(keywords=keywords, types=types, city=city, page_size=5)
        
        if result:
            count = result.get("count", 0)
            print(f"✅ 搜索成功，共 {count} 条结果")
            
            pois = self.get_pois(result)
            for i, poi in enumerate(pois, 1):
                print(f"\n  [{i}] {poi.get('name')}")
                print(f"      地址: {poi.get('address')}")
                print(f"      类型: {poi.get('type')}")
                print(f"      坐标: {poi.get('location')}")
                print(f"      区域: {poi.get('pname')} {poi.get('cityname')} {poi.get('adname')}")
        else:
            print("❌ 搜索失败，请检查参数或API密钥")
        
        print(f"{'='*60}\n")
        return result
