"""
高德地图 Web 服务 API Python SDK
Gaode Maps Web Services API Python SDK

基于官方文档: https://lbs.amap.com/api/webservice/guide/api

功能模块:
- Geocoder: 地理编码 (地址 → 经纬度)
- ReGeocoder: 逆地理编码 (经纬度 → 地址)
- POISearch: POI搜索 (关键字/周边/多边形/ID)
- Direction: 路径规划 (步行/公交/驾车/骑行)
- Distance: 距离测量
- Convert: 坐标转换
- District: 行政区划查询
"""

__version__ = "1.0.0"
__author__ = "Code 小哥"
__all__ = [
    "GaodeClient",
    "Geocoder",
    "ReGeocoder",
    "POISearch",
    "Direction",
    "Distance",
    "Convert",
    "District",
]

from .client import GaodeClient
from .geocoder import Geocoder
from .regeocoder import ReGeocoder
from .poi_search import POISearch
from .direction import Direction
from .distance import Distance
from .convert import Convert
from .district import District
