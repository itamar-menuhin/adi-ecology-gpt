"""
INPA Spatial Lookup — לשימוש ה-GPT
קבצי Knowledge: inpa_nature_reserves.geojson, inpa_national_parks.geojson, inpa_ecological_corridors.geojson

פונקציות לבדיקת:
1. האם תחום התוכנית חופף / סמוך למסדרון אקולוגי ארצי
2. המרחק לשמורת הטבע / גן הלאומי הקרובים ביותר
3. רשימת שמורות בתוך רדיוס נתון
"""

import json, math


def haversine_km(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (math.sin(dlat/2)**2 +
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2)
    return R * 2 * math.asin(math.sqrt(a))


def point_in_bbox(lon, lat, bbox_coords):
    """Check if point is inside a bbox polygon"""
    lons = [c[0] for c in bbox_coords[0]]
    lats = [c[1] for c in bbox_coords[0]]
    return (min(lons) <= lon <= max(lons) and min(lats) <= lat <= max(lats))


def bbox_distance_km(project_center_lat, project_center_lon, feature):
    """Distance from project center to nearest point of feature bbox"""
    coords = feature["geometry"]["coordinates"][0]
    lons = [c[0] for c in coords]
    lats = [c[1] for c in coords]
    lon_min, lon_max = min(lons), max(lons)
    lat_min, lat_max = min(lats), max(lats)

    # Nearest point on bbox to project center
    nearest_lon = max(lon_min, min(project_center_lon, lon_max))
    nearest_lat = max(lat_min, min(project_center_lat, lat_max))
    return haversine_km(project_center_lat, project_center_lon, nearest_lat, nearest_lon)


def check_inpa_context(project_center_lat, project_center_lon,
                       reserves_path, parks_path, corridors_path,
                       buffer_km=5.0):
    """
    Main function: given project center coordinates, return ecological context.

    Returns dict with:
    - inside_reserve: bool + name
    - inside_corridor: bool + name
    - nearest_reserve: name + distance_km
    - nearest_park: name + distance_km
    - reserves_within_5km: list of names
    - corridors_within_5km: list of names
    """
    with open(reserves_path, encoding="utf-8") as f:
        reserves = json.load(f)["features"]
    with open(parks_path, encoding="utf-8") as f:
        parks = json.load(f)["features"]
    with open(corridors_path, encoding="utf-8") as f:
        corridors = json.load(f)["features"]

    result = {
        "inside_reserve": False,
        "inside_reserve_name": None,
        "inside_corridor": False,
        "inside_corridor_name": None,
        "nearest_reserve": None,
        "nearest_reserve_km": None,
        "nearest_park": None,
        "nearest_park_km": None,
        "reserves_within_buffer": [],
        "parks_within_buffer": [],
        "corridors_within_buffer": [],
    }

    # Check reserves
    reserve_dists = []
    for feat in reserves:
        coords = feat["geometry"]["coordinates"]
        inside = point_in_bbox(project_center_lon, project_center_lat, coords)
        dist = bbox_distance_km(project_center_lat, project_center_lon, feat)
        name = feat["properties"]["name"]
        reserve_dists.append((dist, name, inside))
        if inside:
            result["inside_reserve"] = True
            result["inside_reserve_name"] = name
        if dist <= buffer_km:
            result["reserves_within_buffer"].append(f"{name} ({dist:.1f} ק\"מ)")

    reserve_dists.sort()
    if reserve_dists:
        result["nearest_reserve"] = reserve_dists[0][1]
        result["nearest_reserve_km"] = round(reserve_dists[0][0], 1)

    # Check parks
    park_dists = []
    for feat in parks:
        dist = bbox_distance_km(project_center_lat, project_center_lon, feat)
        name = feat["properties"]["name"]
        park_dists.append((dist, name))
        if dist <= buffer_km:
            result["parks_within_buffer"].append(f"{name} ({dist:.1f} ק\"מ)")

    park_dists.sort()
    if park_dists:
        result["nearest_park"] = park_dists[0][1]
        result["nearest_park_km"] = round(park_dists[0][0], 1)

    # Check corridors
    for feat in corridors:
        coords = feat["geometry"]["coordinates"]
        inside = point_in_bbox(project_center_lon, project_center_lat, coords)
        dist = bbox_distance_km(project_center_lat, project_center_lon, feat)
        name = feat["properties"]["name"]
        if inside:
            result["inside_corridor"] = True
            result["inside_corridor_name"] = name
        if dist <= buffer_km:
            result["corridors_within_buffer"].append(f"{name} ({dist:.1f} ק\"מ)")

    return result


def format_inpa_report(result):
    """Format result as Hebrew text for inclusion in ecological chapter"""
    lines = []

    if result["inside_reserve"]:
        lines.append(f"⚠️  תחום התוכנית נמצא בתוך שמורת טבע: {result['inside_reserve_name']}")
    else:
        lines.append(f"✅ תחום התוכנית אינו נמצא בתוך שמורת טבע.")
        lines.append(f"   שמורת הטבע הקרובה ביותר: {result['nearest_reserve']} ({result['nearest_reserve_km']} ק\"מ)")

    if result["inside_corridor"]:
        lines.append(f"⚠️  תחום התוכנית חופף למסדרון אקולוגי ארצי: {result['inside_corridor_name']}")
    else:
        lines.append(f"✅ תחום התוכנית אינו חופף למסדרון אקולוגי ארצי.")

    if result["reserves_within_buffer"]:
        lines.append(f"   שמורות בסביבת 5 ק\"מ: {', '.join(result['reserves_within_buffer'])}")

    if result["corridors_within_buffer"]:
        lines.append(f"   מסדרונות בסביבת 5 ק\"מ: {', '.join(result['corridors_within_buffer'])}")

    if result["nearest_park"]:
        lines.append(f"   גן לאומי קרוב ביותר: {result['nearest_park']} ({result['nearest_park_km']} ק\"מ)")

    return "\n".join(lines)


# ---- TEST ----
if __name__ == "__main__":
    BASE = "/home/claude"
    tests = [
        ("נחל עוז", 31.35, 34.48),
        ("חפציבה / עמק חרוד", 32.48, 35.42),
        ("כפר הנשיא", 32.97, 35.62),
        ("טללים / משאבי שדה", 31.10, 34.60),
        ("נווה אור", 32.48, 35.55),
    ]

    for name, lat, lon in tests:
        print(f"\n=== {name} ({lat}, {lon}) ===")
        r = check_inpa_context(lat, lon,
            f"{BASE}/inpa_nature_reserves.geojson",
            f"{BASE}/inpa_national_parks.geojson",
            f"{BASE}/inpa_ecological_corridors.geojson")
        print(format_inpa_report(r))
