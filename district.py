"""
行政区划模块
行政区划查询

API: https://lbs.amap.com/api/webservice/guide/api/district
URL: https://restapi.amap.com/v3/config/district?parameters
"""

import time
import requests
from typing import Optional, Dict, Any, List


class District:
    """
    高德地图行政区划查询服务
    
    支持查询省市区县等行政区划信息
    """
    
    API_URL = "https://restapi.amap.com/v3/config/district"
    
    def __init__(self, key: str, timeout: int = 30, retry: int = 3):
        self.key = key
        self.timeout = timeout
        self.retry = retry
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        })
    
    def query(
        self,
        keywords: str,
        subdistrict: int = 1,
        page: int = None,
        offset: int = None,
        extensions: str = "base",
    ) -> Optional[Dict[str, Any]]:
        """
        行政区划查询
        
        Args:
            keywords: 查询关键字（支持多关键字用 | 分隔）
                     可以是行政区名称、拼音、简写
            subdistrict: 显示下级行政区级别
                0: 不显示下级行政区
                1: 显示下一级行政区（如北京市显示朝阳区等）
                2: 显示下两级行政区
                3: 显示下三级行政区
            page: 分页页码
            offset: 每页显示数量
            extensions: 返回类型
                "base": 不显示边界坐标
                "all": 显示边界坐标
        
        Returns:
            行政区划结果
        """
        params = {
            "key": self.key,
            "keywords": keywords,
            "subdistrict": str(subdistrict),
            "extensions": extensions,
        }
        
        if page is not None:
            params["page"] = str(page)
        
        if offset is not None:
            params["offset"] = str(offset)
        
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
                    print(f"行政区划查询失败: {info}")
                    return data
                    
            except requests.RequestException as e:
                if attempt < self.retry - 1:
                    time.sleep(1 * (attempt + 1))
                else:
                    print(f"网络请求失败: {e}")
                    return None
        
        return None
    
    def get_provinces(self) -> Optional[List[Dict[str, Any]]]:
        """
        获取所有省份
        
        Returns:
            省份列表
        """
        result = self.query("中国", subdistrict=1)
        if result and "districts" in result:
            return result["districts"]
        return None
    
    def get_cities(self, province: str) -> Optional[List[Dict[str, Any]]]:
        """
        获取省份下的城市
        
        Args:
            province: 省份名称
        
        Returns:
            城市列表
        """
        result = self.query(province, subdistrict=1)
        if result and "districts" in result:
            districts = result["districts"]
            if districts and "districts" in districts[0]:
                return districts[0]["districts"]
        return None
    
    def get_districts(self, city: str) -> Optional[List[Dict[str, Any]]]:
        """
        获取城市下的区县
        
        Args:
            city: 城市名称
        
        Returns:
            区县列表
        """
        result = self.query(city, subdistrict=1)
        if result and "districts" in result:
            districts = result["districts"]
            if districts and "districts" in districts[0]:
                return districts[0]["districts"]
        return None
    
    def get_boundary(self, name: str) -> Optional[str]:
        """
        获取行政区边界坐标
        
        Args:
            name: 行政区名称
        
        Returns:
            边界坐标字符串
        """
        result = self.query(name, subdistrict=0, extensions="all")
        if result and "districts" in result:
            districts = result["districts"]
            if districts and "polyline" in districts[0]:
                return districts[0]["polyline"]
        return None
    
    def test(self, keywords: str, subdistrict: int = 1) -> Optional[dict]:
        """
        测试行政区划查询
        """
        print(f"\n{'='*60}")
        print(f"行政区划查询测试")
        print(f"{'='*60}")
        print(f"关键字: {keywords}")
        print(f"下级层级: {subdistrict}")
        print("-" * 60)
        
        result = self.query(keywords, subdistrict=subdistrict)
        
        if result and "districts" in result:
            districts = result["districts"]
            print(f"✅ 查询成功！共 {len(districts)} 个结果")
            
            for district in districts[:5]:
                print(f"\n  {district.get('name')}")
                print(f"    编码: {district.get('adcode')}")
                print(f"    中心: {district.get('center')}")
                
                if subdistrict > 0 and "districts" in district:
                    children = district["districts"]
                    print(f"    下级: {len(children)} 个")
        else:
            print("❌ 查询失败")
        
        print(f"{'='*60}\n")
        return result
