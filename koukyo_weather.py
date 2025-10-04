import time, requests
from datetime import datetime

OM_URL = "https://api.open-meteo.com/v1/forecast"

latitude = [35.6835979]
longitude = [139.7541839]

def current_temp(lat: float, lon: float) -> float:
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": "true",
        "timezone": "auto",
    }
    r = requests.get(OM_URL, params=params, timeout=10)
    
    try:
        r.raise_for_status()
        data = r.json() or {}
        current_weather = data.get("current_weather") or {}
        if "temperature" not in current_weather:
            raise requests.exceptions.RequestException()
    except Exception as e:
        return e
    return float(current_weather["temperature"])

def main():
    try:
        temp_c = current_temp(latitude, longitude)
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{now}] 皇居 の現在気温は、{temp_c:.1f}℃")
    except Exception as e:
        print(f"エラー: 情報を取得できませんでした {e}")

if __name__ == "__main__":
    main()