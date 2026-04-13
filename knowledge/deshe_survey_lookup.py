
# --- קוד לשימוש ה-GPT לאיתור סקרי דש"א רלוונטיים ---
import json
import math

def haversine_km(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2
    return R * 2 * math.asin(math.sqrt(a))

def find_relevant_surveys(project_center_lat, project_center_lon, geojson_path, max_results=4):
    """
    Given a project center point, returns the most relevant deshe surveys.
    
    Scoring: intersection > containment > distance (weighted by recency).
    """
    with open(geojson_path, encoding="utf-8") as f:
        surveys = json.load(f)["features"]
    
    results = []
    for s in surveys:
        props = s["properties"]
        coords = s["geometry"]["coordinates"][0]
        lons = [c[0] for c in coords]
        lats = [c[1] for c in coords]
        lon_min, lon_max = min(lons), max(lons)
        lat_min, lat_max = min(lats), max(lats)
        
        # Check intersection (project point inside survey bbox)
        inside = (lon_min <= project_center_lon <= lon_max and 
                  lat_min <= project_center_lat <= lat_max)
        
        # Distance from project center to survey bbox center
        cx, cy = props["center_lon"], props["center_lat"]
        dist_km = haversine_km(project_center_lat, project_center_lon, cy, cx)
        
        # Recency score (newer = better)
        year_str = props["year"].replace("החל מ-", "").split(",")[0].split("-")[-1].strip()
        try:
            year = int(year_str)
        except:
            year = 2010
        recency_bonus = (year - 2000) * 2  # 2 km bonus per year since 2000
        
        # Skip "ארצי" from distance ranking — always include separately
        if props["region"] == "ארצי":
            continue
        
        # Effective distance after recency bonus
        effective_dist = max(0, dist_km - recency_bonus)
        
        results.append({
            "name": props["name"],
            "year": props["year"],
            "url": props["url"],
            "notes": props["notes"],
            "inside": inside,
            "dist_km": round(dist_km, 1),
            "effective_dist": round(effective_dist, 1)
        })
    
    # Sort: first inside-bbox surveys (by effective_dist), then outside
    inside_surveys = sorted([r for r in results if r["inside"]], key=lambda x: x["effective_dist"])
    outside_surveys = sorted([r for r in results if not r["inside"]], key=lambda x: x["effective_dist"])
    
    combined = inside_surveys + outside_surveys
    return combined[:max_results]

# Example usage:
# results = find_relevant_surveys(32.48, 35.55, "deshe_surveys_geo.geojson")
# for r in results:
#     print(f"{'✅ חופף' if r['inside'] else f'{r["dist_km"]} ק"מ'} | {r['name']} ({r['year']}) | {r['notes']}")
