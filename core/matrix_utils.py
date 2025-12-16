"""
Mesafe Matrisi Hesaplama ve Yardımcı Fonksiyonlar
"""
import googlemaps
import numpy as np
from typing import List, Dict, Tuple
import os
import streamlit as st

def get_google_maps_client():
    """Google Maps API istemcisini oluşturur"""
    api_key = None
    
    # Önce Streamlit secrets'tan dene
    try:
        api_key = st.secrets["GOOGLE_MAPS_API_KEY"]
    except:
        pass
    
    # Sonra environment variable'dan dene
    if not api_key:
        api_key = os.getenv("GOOGLE_MAPS_API_KEY")
    
    if not api_key:
        raise ValueError("Google Maps API anahtarı bulunamadı! Lütfen .streamlit/secrets.toml veya .env dosyasına ekleyin.")
    
    return googlemaps.Client(key=api_key)

def get_coordinates_list(ponds_data: Dict) -> List[Tuple[float, float]]:
    """Gölet verilerinden koordinat listesi oluşturur"""
    coordinates = []
    for pond_name, pond_info in ponds_data.items():
        coordinates.append((pond_info["lat"], pond_info["lng"]))
    return coordinates

def calculate_distance_matrix(ponds_data: Dict, client) -> Tuple[np.ndarray, List[str]]:
    """
    Google Maps Distance Matrix API veya Haversine ile mesafe matrisi oluşturur
    
    Returns:
        distance_matrix: Mesafe matrisi (km cinsinden)
        pond_names: Gölet isimleri listesi
    """
    pond_names = list(ponds_data.keys())
    n = len(pond_names)
    distance_matrix = np.zeros((n, n))
    
    # Koordinat listesi oluştur
    coordinates = get_coordinates_list(ponds_data)
    
    st.info(f"Mesafe matrisi hesaplanıyor... ({n}x{n} = {n*n} mesafe hesaplaması)")
    progress_bar = st.progress(0)
    
    # Google Maps API'yi dene, başarısız olursa Haversine kullan
    api_success = False
    try:
        # Tüm koordinatları string formatına çevir
        origins = [f"{coord[0]},{coord[1]}" for coord in coordinates]
        destinations = origins.copy()
        
        # Distance Matrix API çağrısı
        result = client.distance_matrix(
            origins=origins,
            destinations=destinations,
            mode="driving",
            units="metric"
        )
        
        if result and result['status'] == 'OK':
            # Sonuçları matrise yaz
            for i, row in enumerate(result['rows']):
                for j, element in enumerate(row['elements']):
                    if element['status'] == 'OK':
                        distance_matrix[i][j] = element['distance']['value'] / 1000.0
                    else:
                        # Hata durumunda Haversine kullan
                        from core.haversine import haversine_distance
                        distance_matrix[i][j] = haversine_distance(
                            coordinates[i], coordinates[j]
                        )
            api_success = True  # API başarılı
            progress_bar.progress(1.0)
    except Exception as e:
        st.info(f"Google Maps API kullanılamıyor: {str(e)[:100]}. Haversine formülü (kuş uçuşu mesafe) kullanılıyor...")
        api_success = False
    
    # API başarısız olduysa Haversine ile hesapla
    if not api_success:
        from core.haversine import haversine_distance
        for i in range(n):
            for j in range(n):
                if i == j:
                    distance_matrix[i][j] = 0
                else:
                    distance_matrix[i][j] = haversine_distance(
                        coordinates[i], coordinates[j]
                    )
                
                # Progress güncelle
                progress = ((i * n + j + 1) / (n * n))
                progress_bar.progress(progress)
    
    progress_bar.empty()
    st.success("Mesafe matrisi başarıyla oluşturuldu!")
    
    return distance_matrix, pond_names

def get_distance_between(pond1: str, pond2: str, distance_matrix: np.ndarray, 
                         pond_names: List[str]) -> float:
    """İki gölet arasındaki mesafeyi döndürür"""
    i = pond_names.index(pond1)
    j = pond_names.index(pond2)
    return distance_matrix[i][j]

