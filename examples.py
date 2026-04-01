#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
高德地图 API 使用示例
"""

from gaode import (
    GaodeClient,
    Geocoder,
    ReGeocoder,
    POISearch,
    Direction,
    Distance,
    Convert,
    District,
)


def example_geocoder():
    """地理编码示例"""
    print("=" * 60)
    print("示例1: 地理编码 (地址 → 经纬度)")
    print("=" * 60)
    
    API_KEY = "你的API密钥"  # 替换为你的密钥
    
    geocoder = Geocoder(API_KEY)
    
    # 单个地址查询
    result = geocoder.geocode("北京市朝阳区阜通东大街6号")
    if result:
        print(f"地址: 北京市朝阳区阜通东大街6号")
        print(f"坐标: {result.get('location')}")
        print(f"区: {result.get('district')}")


def example_regeocoder():
    """逆地理编码示例"""
    print("\n" + "=" * 60)
    print("示例2: 逆地理编码 (经纬度 → 地址)")
    print("=" * 60)
    
    API_KEY = "你的API密钥"
    
    regeocoder = ReGeocoder(API_KEY)
    
    # 经纬度查询地址
    result = regeocoder.geocode("116.480881,39.989410", extensions="all")
    if result:
        print(f"坐标: 116.480881,39.989410")
        print(f"地址: {result.get('formatted_address')}")
        pois = result.get("pois", [])
        print(f"附近POI: {len(pois)} 个")


def example_poi_search():
    """POI搜索示例"""
    print("\n" + "=" * 60)
    print("示例3: POI搜索")
    print("=" * 60)
    
    API_KEY = "你的API密钥"
    
    poi = POISearch(API_KEY)
    
    # 关键字搜索
    result = poi.text_search(keywords="银行", city="北京", page_size=5)
    if result and result.get("pois"):
        print("搜索 '银行' 结果:")
        for p in result["pois"][:5]:
            print(f"  - {p.get('name')}: {p.get('address')}")


def example_direction():
    """路径规划示例"""
    print("\n" + "=" * 60)
    print("示例4: 路径规划")
    print("=" * 60)
    
    API_KEY = "你的API密钥"
    
    direction = Direction(API_KEY)
    
    # 驾车路线
    result = direction.driving(
        origin="116.481028,39.989643",
        destination="116.465302,40.004717",
        strategy=10
    )
    if result:
        print("驾车路线规划成功")


def example_distance():
    """距离测量示例"""
    print("\n" + "=" * 60)
    print("示例5: 距离测量")
    print("=" * 60)
    
    API_KEY = "你的API密钥"
    
    distance = Distance(API_KEY)
    
    result = distance.measure_driving(
        origins=["116.481028,39.989643"],
        destination="116.465302,40.004717"
    )
    if result:
        print("距离测量成功")


def example_convert():
    """坐标转换示例"""
    print("\n" + "=" * 60)
    print("示例6: 坐标转换")
    print("=" * 60)
    
    API_KEY = "你的API密钥"
    
    convert = Convert(API_KEY)
    
    # GPS坐标转高德坐标
    result = convert.gps_to_gaode("116.481028,39.989643")
    if result:
        print(f"原始: 116.481028,39.989643")
        print(f"转换后: {result.get('locations')}")


def example_district():
    """行政区划示例"""
    print("\n" + "=" * 60)
    print("示例7: 行政区划查询")
    print("=" * 60)
    
    API_KEY = "你的API密钥"
    
    district = District(API_KEY)
    
    result = district.query("北京", subdistrict=1)
    if result and result.get("districts"):
        print(f"查询: 北京")
        for d in result["districts"]:
            print(f"  {d.get('name')}: {len(d.get('districts', []))} 个下级")


def example_unified_client():
    """统一客户端示例"""
    print("\n" + "=" * 60)
    print("示例8: 使用统一客户端")
    print("=" * 60)
    
    API_KEY = "你的API密钥"
    
    client = GaodeClient(API_KEY)
    
    # 地理编码
    result = client.geocode("北京天安门")
    print(f"地理编码: {result}")
    
    # POI搜索
    result = client.search_poi("餐厅", city="北京", page_size=3)
    if result and result.get("pois"):
        print(f"POI结果: {len(result['pois'])} 条")


def main():
    """主函数"""
    print("高德地图 Web 服务 API - Python SDK")
    print("=" * 60)
    print("\n⚠️ 使用前请先:")
    print("1. 到 https://lbs.amap.com 注册并申请 API Key")
    print("2. 替换示例代码中的 '你的API密钥'")
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
