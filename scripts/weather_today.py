#!/usr/bin/env python3
"""读取当天天气信息并显示。使用 Open-Meteo API（免费，无需密钥）。"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.request
import urllib.parse
from datetime import datetime


WEATHER_CODE_DESC = {
    0: "晴天",
    1: "基本晴朗", 2: "局部多云", 3: "阴天",
    45: "雾", 48: "冻雾",
    51: "小毛毛雨", 53: "中毛毛雨", 55: "大毛毛雨",
    61: "小雨", 63: "中雨", 65: "大雨",
    71: "小雪", 73: "中雪", 75: "大雪", 77: "雪粒",
    80: "小阵雨", 81: "中阵雨", 82: "大阵雨",
    85: "小阵雪", 86: "大阵雪",
    95: "雷暴", 96: "雷暴伴小冰雹", 99: "雷暴伴大冰雹",
}

WIND_DIRECTIONS = ["北", "东北", "东", "东南", "南", "西南", "西", "西北"]


def fetch_json(url: str) -> dict:
    with urllib.request.urlopen(url, timeout=10) as resp:
        return json.loads(resp.read().decode())


def geocode(city: str) -> tuple[float, float, str]:
    """将城市名解析为经纬度，返回 (latitude, longitude, display_name)。"""
    params = urllib.parse.urlencode({"name": city, "count": 1, "language": "zh", "format": "json"})
    data = fetch_json(f"https://geocoding-api.open-meteo.com/v1/search?{params}")
    results = data.get("results")
    if not results:
        raise ValueError(f"找不到城市: {city}")
    r = results[0]
    name = r.get("name", city)
    country = r.get("country", "")
    return r["latitude"], r["longitude"], f"{name}, {country}"


def get_weather(lat: float, lon: float) -> dict:
    params = urllib.parse.urlencode({
        "latitude": lat,
        "longitude": lon,
        "current": ",".join([
            "temperature_2m",
            "apparent_temperature",
            "relative_humidity_2m",
            "precipitation",
            "weather_code",
            "wind_speed_10m",
            "wind_direction_10m",
            "surface_pressure",
            "uv_index",
            "is_day",
        ]),
        "daily": ",".join([
            "temperature_2m_max",
            "temperature_2m_min",
            "precipitation_sum",
            "sunrise",
            "sunset",
        ]),
        "timezone": "auto",
        "forecast_days": 1,
    })
    return fetch_json(f"https://api.open-meteo.com/v1/forecast?{params}")


def wind_direction_label(degrees: float) -> str:
    idx = round(degrees / 45) % 8
    return WIND_DIRECTIONS[idx]


def format_report(location: str, data: dict) -> str:
    cur = data["current"]
    daily = data["daily"]
    tz = data.get("timezone", "")
    now = datetime.fromisoformat(cur["time"])

    code = cur.get("weather_code", 0)
    desc = WEATHER_CODE_DESC.get(code, f"未知({code})")
    day_night = "白天" if cur.get("is_day") else "夜间"

    wind_deg = cur.get("wind_direction_10m", 0)
    wind_dir = wind_direction_label(wind_deg)

    lines = [
        f"{'=' * 40}",
        f"  {location} 当日天气报告",
        f"  {now.strftime('%Y年%m月%d日 %H:%M')}  ({tz})",
        f"{'=' * 40}",
        f"  天气状况:  {desc} ({day_night})",
        f"  气    温:  {cur['temperature_2m']:.1f}°C  (体感 {cur['apparent_temperature']:.1f}°C)",
        f"  最高/最低: {daily['temperature_2m_max'][0]:.1f}°C / {daily['temperature_2m_min'][0]:.1f}°C",
        f"  相对湿度:  {cur['relative_humidity_2m']}%",
        f"  降    水:  {cur['precipitation']:.1f} mm",
        f"  日降水量:  {daily['precipitation_sum'][0]:.1f} mm",
        f"  风    速:  {cur['wind_speed_10m']:.1f} km/h  ({wind_dir}风)",
        f"  气    压:  {cur['surface_pressure']:.0f} hPa",
        f"  UV 指数:   {cur.get('uv_index', 'N/A')}",
        f"  日    出:  {daily['sunrise'][0][11:]}",
        f"  日    落:  {daily['sunset'][0][11:]}",
        f"{'=' * 40}",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="查询当天天气")
    parser.add_argument("city", nargs="?", default="Beijing", help="城市名称（默认：Beijing）")
    parser.add_argument("--lat", type=float, help="纬度（与 --lon 配合使用，跳过地理编码）")
    parser.add_argument("--lon", type=float, help="经度（与 --lat 配合使用，跳过地理编码）")
    parser.add_argument("--json", dest="output_json", action="store_true", help="输出原始 JSON 数据")
    args = parser.parse_args()

    try:
        if args.lat is not None and args.lon is not None:
            lat, lon = args.lat, args.lon
            location = f"{lat:.4f}°N, {lon:.4f}°E"
        else:
            lat, lon, location = geocode(args.city)

        data = get_weather(lat, lon)

        if args.output_json:
            print(json.dumps(data, ensure_ascii=False, indent=2))
        else:
            print(format_report(location, data))

    except ValueError as e:
        print(f"错误: {e}", file=sys.stderr)
        sys.exit(1)
    except OSError as e:
        print(f"网络错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
