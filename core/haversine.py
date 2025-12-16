"""
Haversine formülü ile mesafe hesaplama (fallback)
"""
import math

def haversine_distance(coord1: tuple, coord2: tuple) -> float:
    """
    İki koordinat arasındaki mesafeyi Haversine formülü ile hesaplar
    
    Args:
        coord1: (lat, lng) tuple
        coord2: (lat, lng) tuple
    
    Returns:
        Mesafe (km cinsinden)
    """
    # Dünya yarıçapı (km)
    R = 6371.0
    
    lat1, lon1 = math.radians(coord1[0]), math.radians(coord1[1])
    lat2, lon2 = math.radians(coord2[0]), math.radians(coord2[1])
    
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    
    a = math.sin(dlat / 2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2)**2
    c = 2 * math.asin(math.sqrt(a))
    
    distance = R * c
    return distance

