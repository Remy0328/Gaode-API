# 高德地图 Web 服务 API Python SDK

基于高德地图官方 HTTP API 的 Python 开发包。

## 功能模块

| 模块 | 功能 | API |
|------|------|-----|
| `Geocoder` | 地理编码（地址→经纬度） | `/v3/geocode/geo` |
| `ReGeocoder` | 逆地理编码（经纬度→地址） | `/v3/geocode/regeo` |
| `POISearch` | POI搜索（关键字/周边/多边形） | `/v5/place/text` |
| `Direction` | 路径规划（步行/公交/驾车/骑行） | `/v3/direction/*` |
| `Distance` | 距离测量 | `/v3/distance` |
| `Convert` | 坐标转换 | `/v3/assistant/coordinate/convert` |
| `District` | 行政区划查询 | `/v3/config/district` |

## 安装

```bash
pip install requests
```

或者只复制 `gaode/` 文件夹到你的项目。

## 使用前准备

1. 访问 [高德地图开放平台](https://lbs.amap.com)
2. 注册账号并 [申请 Web 服务 API Key](https://lbs.amap.com/dev/)
3. 在控制台配置所需服务权限

## 快速开始

### 使用统一客户端

```python
from gaode import GaodeClient

client = GaodeClient(key="你的API密钥")

# 地理编码
result = client.geocode("北京市朝阳区阜通东大街6号")
# {'location': '116.480881,39.989410', 'province': '北京市', ...}

# 逆地理编码
result = client.regeocode("116.480881,39.989410", extensions="all")
# {'formatted_address': '...', 'pois': [...], ...}

# POI搜索
result = client.search_poi(keywords="餐厅", city="北京")

# 驾车路线规划
result = client.driving_route(
    origin="116.481028,39.989643",
    destination="116.465302,40.004717"
)
```

### 使用独立模块

```python
from gaode import Geocoder, ReGeocoder, POISearch, Direction

# 地理编码
geocoder = Geocoder(key="你的密钥")
result = geocoder.geocode("北京天安门")

# 逆地理编码
regeocoder = ReGeocoder(key="你的密钥")
result = regeocoder.geocode("116.480881,39.989410", extensions="all")

# POI搜索
poi = POISearch(key="你的密钥")
result = poi.text_search(keywords="银行", city="北京")

# 周边搜索
result = poi.around_search(location="116.404,39.915", radius=1000)

# 驾车路线规划
direction = Direction(key="你的密钥")
result = direction.driving(origin, destination, strategy=10)
```

## API 详解

### 地理编码 (Geocoder)

```python
from gaode import Geocoder

geocoder = Geocoder(key="你的密钥")

# 单个地址查询
result = geocoder.geocode("北京市朝阳区阜通东大街6号")
# 返回: {
#     'location': '116.480881,39.989410',
#     'province': '北京市',
#     'city': '北京市',
#     'district': '朝阳区',
#     'adcode': '110105',
#     'street': '阜通东大街',
#     'number': '6号',
#     'level': '门牌号'
# }

# 批量查询
results = geocoder.geocode_batch(["地址1", "地址2", "地址3"])

# 测试方法
geocoder.test("北京市朝阳区阜通东大街6号")
```

### 逆地理编码 (ReGeocoder)

```python
from gaode import ReGeocoder

regeocoder = ReGeocoder(key="你的密钥")

# 经纬度查询地址
result = regeocoder.geocode("116.480881,39.989410", extensions="all")
# 返回: {
#     'formatted_address': '北京市朝阳区阜通东大街6号',
#     'addressComponent': {
#         'country': '中国',
#         'province': '北京市',
#         'city': '朝阳区',
#         'district': '朝阳区',
#         'adcode': '110105',
#         'township': '望京街道',
#         'streetNumber': {...}
#     },
#     'pois': [...],  # extensions=all 时返回
#     'roads': [...],
#     'aois': [...]
# }

# 获取地址字符串
address = regeocoder.get_address("116.480881,39.989410")

# 测试方法
regeocoder.test("116.480881,39.989410", extensions="all")
```

### POI搜索 (POISearch)

```python
from gaode import POISearch

poi = POISearch(key="你的密钥")

# 关键字搜索
result = poi.text_search(
    keywords="银行|餐厅",
    city="北京",
    city_limit=True,
    page_size=10
)

# 周边搜索
result = poi.around_search(
    location="116.404,39.915",
    keywords="餐厅",
    radius=2000,
    sortrule="distance"
)

# 多边形搜索
result = poi.polygon_search(
    polygon="116.3,39.9|116.5,39.9|116.5,40.0|116.3,40.0"
)

# ID搜索
result = poi.detail_search(id="B000A0XX5X")

# 测试方法
poi.test(keywords="餐厅", city="北京")
```

### 路径规划 (Direction)

```python
from gaode import Direction

direction = Direction(key="你的密钥")

# 步行路线
result = direction.walking(
    origin="116.481028,39.989643",
    destination="116.465302,40.004717"
)

# 驾车路线
result = direction.driving(
    origin="116.481028,39.989643",
    destination="116.465302,40.004717",
    strategy=10,  # 躲避拥堵
    extensions="all",
    waypoints="116.49,39.99"  # 途经点
)

# 公交路线
result = direction.transit(
    origin="116.481028,39.989643",
    destination="116.465302,40.004717",
    city="北京",
    strategy=0  # 最快捷
)

# 骑行路线
result = direction.bicycling(
    origin="116.481028,39.989643",
    destination="116.465302,40.004717"
)

# 测试方法
direction.test_driving(
    origin="116.481028,39.989643",
    destination="116.465302,40.004717",
    strategy=10
)
```

### 距离测量 (Distance)

```python
from gaode import Distance

distance = Distance(key="你的密钥")

# 驾车距离
result = distance.measure_driving(
    origins=["116.481028,39.989643", "116.481029,39.989644"],
    destination="116.465302,40.004717"
)

# 步行距离
result = distance.measure_walking(
    origins=["116.481028,39.989643"],
    destination="116.465302,40.004717"
)

# 测试方法
distance.test(
    origins=["116.481028,39.989643"],
    destination="116.465302,40.004717",
    type="1"
)
```

### 坐标转换 (Convert)

```python
from gaode import Convert

convert = Convert(key="你的密钥")

# GPS坐标转高德坐标
result = convert.gps_to_gaode("116.481028,39.989643")

# 百度坐标转高德坐标
result = convert.bd09_to_gaode("116.481028,39.989643")

# 测试方法
convert.test("116.481028,39.989643", coordsys="gps")
```

### 行政区划 (District)

```python
from gaode import District

district = District(key="你的密钥")

# 查询行政区
result = district.query("北京", subdistrict=1)

# 获取省份列表
provinces = district.get_provinces()

# 获取城市列表
cities = district.get_cities("北京市")

# 获取区县列表
districts = district.get_districts("北京市")

# 获取边界坐标
boundary = district.get_boundary("朝阳区")

# 测试方法
district.test("北京", subdistrict=2)
```

## 驾车策略说明

| 策略 | 说明 |
|------|------|
| 0 | 速度优先 |
| 1 | 费用优先 |
| 2 | 常规最快 |
| 10 | 躲避拥堵（推荐） |
| 11 | 返回3条最优路线 |
| 12 | 考虑路况 |
| 13 | 不走高速 |
| 14 | 避免收费 |
| 15 | 躲避拥堵&不走高速 |
| 19 | 高速优先 |
| 20 | 躲避拥堵&高速优先 |

## 公交策略说明

| 策略 | 说明 |
|------|------|
| 0 | 最快捷模式 |
| 1 | 最经济模式 |
| 2 | 最少换乘模式 |
| 3 | 最少步行模式 |
| 5 | 不乘地铁模式 |

## 注意事项

⚠️ **使用限制：**
- 请遵守高德地图的服务条款
- 控制请求频率，建议间隔 0.3 秒以上
- 部分 API 需要在控制台配置权限
- POI 搜索服务目前面向企业开发者试用

## 参考链接

- [高德开放平台](https://lbs.amap.com)
- [API 申请页面](https://lbs.amap.com/dev/)
- [Web服务 API 文档](https://lbs.amap.com/api/webservice/guide/api)
- [POI 分类码表](https://lbs.amap.com/api/webservice/download)
