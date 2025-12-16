"""
Görselleştirme Fonksiyonları
Harita çizimi ve grafik oluşturma
"""
import folium
import plotly.graph_objects as go
import numpy as np
from typing import List, Dict, Tuple

def create_route_map(ponds_data: Dict, 
                     path: List[int], 
                     pond_names: List[str],
                     distance: float) -> folium.Map:
    """
    En kısa rotayı harita üzerinde gösterir
    
    Args:
        ponds_data: Gölet verileri
        path: Ziyaret sırası (indeks listesi)
        pond_names: Gölet isimleri
        distance: Toplam mesafe
    
    Returns:
        folium.Map objesi
    """
    # Ankara merkez koordinatları
    center_lat = 39.9334
    center_lng = 32.8597
    
    # Harita oluştur
    m = folium.Map(
        location=[center_lat, center_lng],
        zoom_start=9,
        tiles='OpenStreetMap'
    )
    
    # Göletleri haritaya ekle
    markers = []
    for idx in path:
        pond_name = pond_names[idx]
        pond_info = ponds_data[pond_name]
        lat, lng = pond_info["lat"], pond_info["lng"]
        
        # Marker ekle
        folium.Marker(
            location=[lat, lng],
            popup=f"{pond_name}",
            tooltip=f"{pond_name}",
            icon=folium.Icon(color='blue', icon='tint', prefix='fa')
        ).add_to(m)
        
        markers.append([lat, lng])
    
    # Rota çizgisi ekle
    for i in range(len(markers) - 1):
        folium.PolyLine(
            locations=[markers[i], markers[i + 1]],
            color='red',
            weight=3,
            opacity=0.7
        ).add_to(m)
    
    # Son noktadan başlangıca dönüş
    folium.PolyLine(
        locations=[markers[-1], markers[0]],
        color='red',
        weight=3,
        opacity=0.7,
        dashArray='5, 5'
    ).add_to(m)
    
    # Başlangıç noktasını özel işaretle
    start_idx = path[0]
    start_pond = pond_names[start_idx]
    start_info = ponds_data[start_pond]
    folium.Marker(
        location=[start_info["lat"], start_info["lng"]],
        popup=f"BAŞLANGIÇ: {start_pond}",
        tooltip=f"BAŞLANGIÇ: {start_pond}",
        icon=folium.Icon(color='green', icon='play', prefix='fa')
    ).add_to(m)
    
    # Başlık ekle
    title_html = f'''
    <h3 align="center" style="font-size:20px"><b>En Kısa Rota: {distance:.2f} km</b></h3>
    '''
    m.get_root().html.add_child(folium.Element(title_html))
    
    return m

def create_convergence_plot(convergence_history: List[float]) -> go.Figure:
    """
    İterasyonlara göre mesafe değişimini gösteren grafik
    
    Args:
        convergence_history: Her iterasyondaki en iyi mesafe listesi
    
    Returns:
        plotly.graph_objects.Figure
    """
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=list(range(1, len(convergence_history) + 1)),
        y=convergence_history,
        mode='lines+markers',
        name='En İyi Mesafe',
        line=dict(color='blue', width=2),
        marker=dict(size=5)
    ))
    
    fig.update_layout(
        title='ACO Algoritması Yakınsama Grafiği',
        xaxis_title='İterasyon',
        yaxis_title='Mesafe (km)',
        hovermode='x unified',
        template='plotly_white',
        height=400
    )
    
    return fig

def create_path_text(pond_names: List[str], path: List[int], distance: float) -> str:
    """
    Rota metnini oluşturur
    """
    path_text = "Rota: "
    for i, idx in enumerate(path):
        path_text += pond_names[idx]
        if i < len(path) - 1:
            path_text += " → "
    path_text += f" → {pond_names[path[0]]}"  # Başlangıca dönüş
    path_text += f"\n\nToplam Mesafe: {distance:.2f} km"
    return path_text

