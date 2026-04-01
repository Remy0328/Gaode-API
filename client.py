"""
高德地图 API 客户端
统一管理所有高德地图 API 服务
"""

import requests
from typing import Optional, List, Tuple

from .geocoder import Geocoder
from .regeocoder import ReGeocoder
from .poi_search import POISearch
from .direction import Direction
from .distance import Distance
from .convert import Convert
from .district import District


class GaodeClient:
    """
    高德地图 Web 服务 API 客户端
    
    使用前需要到 https://lbs.amap.com 注册并申请 Key
    """
    
    # API 基础地址
    BASE_URL = "https://restapi.amap.com"
    
    def __init__(self, key: str, timeout: int = 30, retry: int = 3):
        """
        初始化客户端
        
        Args:
            key: API 密钥
            timeout: 请求超时时间（秒）
            retry: 重试次数
        """
        self.key = key
        self.timeout = timeout
        self.retry = retry
        
        # 初始化各服务
        self.geocoder = Geocoder(key, timeout, retry)
        self.regeocoder = ReGeocoder(key, timeout, retry)
        self.poi = POISearch(key, timeout, retry)
        self.direction = Direction(key, timeout, retry)
        self.distance = Distance(key, timeout, retry)
        self.convert = Convert(key, timeout, retry)
        self.district = District(key, timeout, retry)
    
    def geocode(self, address: str, city: str = None) -> Optional[dict]:
        """地理编码: 地址 → 经纬度"""
        return self.geocoder.geocode(address, city)
    
    def regeocode(self, location: str, extensions: str = "base") -> Optional[dict]:
        """
        逆地理编码: 经纬度 → 地址
        
        Args:
            location: 经纬度坐标 "lon,lat"
            extensions: 返回结果控制 "base" 或 "all"
        """
        return self.regeocoder.geocode(location, extensions)
    
    def search_poi(self, keywords: str = None, types: str = None, **kwargs) -> Optional[dict]:
        """
        POI关键字搜索
        
        Args:
            keywords: 关键字
            types: POI类型
            city: 城市
            city_limit: 是否限定城市
        """
        return self.poi.text_search(keywords, types, **kwargs)
    
    def around_poi(self, location: str, keywords: str = None, types: str = None, **kwargs) -> Optional[dict]:
        """
        POI周边搜索
        
        Args:
            location: 中心点坐标 "lon,lat"
            keywords: 关键字
            types: POI类型
            radius: 搜索半径(米)
        """
        return self.poi.around_search(location, keywords, types, **kwargs)
    
    def polygon_poi(self, polygon: str, keywords: str = None, types: str = None, **kwargs) -> Optional[dict]:
        """
        POI多边形搜索
        
        Args:
            polygon: 多边形坐标 "x1,y1|x2,y2|..."
            keywords: 关键字
            types: POI类型
        """
        return self.poi.polygon_search(polygon, keywords, types, **kwargs)
    
    def walking_route(self, origin: str, destination: str) -> Optional[dict]:
        """
        步行路线规划
        
        Args:
            origin: 起点坐标 "lon,lat"
            destination: 终点坐标 "lon,lat"
        """
        return self.direction.walking(origin, destination)
    
    def driving_route(self, origin: str, destination: str, **kwargs) -> Optional[dict]:
        """
        驾车路线规划
        
        Args:
            origin: 起点坐标 "lon,lat"
            destination: 终点坐标 "lon,lat"
            strategy: 导航策略 (0-20)
            waypoints: 途经点
        """
        return self.direction.driving(origin, destination, **kwargs)
    
    def transit_route(self, origin: str, destination: str, city: str, **kwargs) -> Optional[dict]:
        """
        公交路线规划
        
        Args:
            origin: 起点坐标 "lon,lat"
            destination: 终点坐标 "lon,lat"
            city: 起点城市
            strategy: 换乘策略
        """
        return self.direction.transit(origin, destination, city, **kwargs)
    
    def bicycling_route(self, origin: str, destination: str) -> Optional[dict]:
        """
        骑行路线规划
        
        Args:
            origin: 起点坐标 "lon,lat"
            destination: 终点坐标 "lon,lat"
        """
        return self.direction.bicycling(origin, destination)
    
    def distance_measure(self, origins: List[str], destination: str, type: str = "1") -> Optional[dict]:
        """
        距离测量
        
        Args:
            origins: 起点坐标列表 ["lon,lat", ...]
            destination: 终点坐标 "lon,lat"
            type: 距离类型 (0:直线, 1:驾车, 3:步行)
        """
        return self.distance.measure(origins, destination, type)
    
    def convert_coords(self, locations: str, coordsys: str = "gps") -> Optional[dict]:
        """
        坐标转换
        
        Args:
            locations: 坐标点 "lon,lat;lon,lat;..."
            coordsys: 原始坐标类型 (gps/coordinate/gcj602/gcj03)
        """
        return self.convert.convert(locations, coordsys)
    
    def district_query(self, keywords: str, subdistrict: int = 1) -> Optional[dict]:
        """
        行政区划查询
        
        Args:
            keywords: 行政区名称
            subdistrict: 显示下级行政区级别 (0-3)
        """
        return self.district.query(keywords, subdistrict)
