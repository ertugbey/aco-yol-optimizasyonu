"""
Streamlit Ana Uygulama Dosyası
Karınca Kolonisi Algoritması ile Yol Optimizasyonu
Çevre Bakanlığı Su Numunesi Toplama Rota Optimizasyonu
"""
import streamlit as st
import numpy as np
from data.coordinates import get_all_coordinates, get_pond_names
from core.matrix_utils import get_google_maps_client, calculate_distance_matrix
from core.ant_algorithm import AntColonyOptimization
from visual.plotting import create_route_map, create_convergence_plot, create_path_text
import config

# Sayfa yapılandırması
st.set_page_config(
    page_title="Su Numunesi Rota Optimizasyonu",
    layout="wide"
)

# Başlık
st.title("Çevre Bakanlığı Su Numunesi Toplama Rota Optimizasyonu")
st.markdown("**Ankara'daki 10 Göletten Su Numunesi Toplama için En Kısa Yol Hesaplama**")
st.markdown("---")

# Sidebar - Parametreler
st.sidebar.header("ACO Algoritması Parametreleri")

num_ants = st.sidebar.slider(
    "Karınca Sayısı",
    min_value=5,
    max_value=50,
    value=config.DEFAULT_ANTS,
    step=5,
    help="Daha fazla karınca daha iyi sonuç verebilir ancak hesaplama süresi artar"
)

num_iterations = st.sidebar.slider(
    "İterasyon Sayısı",
    min_value=10,
    max_value=200,
    value=config.DEFAULT_ITERATIONS,
    step=10,
    help="Daha fazla iterasyon daha iyi sonuç verebilir ancak hesaplama süresi artar"
)

alpha = st.sidebar.slider(
    "Alpha (α) - Feromon Önemi",
    min_value=0.1,
    max_value=5.0,
    value=config.DEFAULT_ALPHA,
    step=0.1,
    help="Feromon izinin ne kadar önemli olduğunu belirler"
)

beta = st.sidebar.slider(
    "Beta (β) - Mesafe Önemi",
    min_value=0.1,
    max_value=5.0,
    value=config.DEFAULT_BETA,
    step=0.1,
    help="Mesafenin ne kadar önemli olduğunu belirler"
)

evaporation_rate = st.sidebar.slider(
    "Buharlaşma Oranı",
    min_value=0.1,
    max_value=0.9,
    value=config.DEFAULT_EVAPORATION_RATE,
    step=0.05,
    help="Feromonun ne kadar hızlı buharlaşacağını belirler"
)

# Ana içerik
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Göletler")
    ponds_data = get_all_coordinates()
    pond_names = get_pond_names()
    
    # Gölet listesi
    for i, pond_name in enumerate(pond_names, 1):
        pond_info = ponds_data[pond_name]
        st.write(f"{i}. **{pond_name}** - ({pond_info['lat']:.4f}, {pond_info['lng']:.4f})")

with col2:
    st.subheader("Bilgi")
    st.info("""
    Bu uygulama, Ankara'daki 10 göletten 
    su numunesi toplamak için en kısa 
    rotayı bulur.
    
    **Karınca Kolonisi Algoritması** 
    kullanılmaktadır.
    """)

st.markdown("---")

# Session state'i başlat
if 'results' not in st.session_state:
    st.session_state.results = None
if 'distance_matrix' not in st.session_state:
    st.session_state.distance_matrix = None
if 'pond_names' not in st.session_state:
    st.session_state.pond_names = None

# Algoritma çalıştırma butonu
if st.button("Algoritmayı Çalıştır", type="primary"):
    
    try:
        # Google Maps API istemcisi
        with st.spinner("Google Maps API bağlantısı kuruluyor..."):
            gmaps_client = get_google_maps_client()
        
        # Mesafe matrisi hesaplama
        with st.spinner("Mesafe matrisi hesaplanıyor..."):
            distance_matrix, pond_names = calculate_distance_matrix(ponds_data, gmaps_client)
            # Session state'e kaydet
            st.session_state.distance_matrix = distance_matrix
            st.session_state.pond_names = pond_names
        
        # ACO algoritması
        st.subheader("Optimizasyon Sonuçları")
        
        with st.spinner(f"ACO algoritması çalışıyor... ({num_iterations} iterasyon)"):
            aco = AntColonyOptimization(
                distance_matrix=distance_matrix,
                alpha=alpha,
                beta=beta,
                evaporation_rate=evaporation_rate,
                num_ants=num_ants,
                num_iterations=num_iterations
            )
            
            result = aco.solve(start_city=0)
        
        # Sonuçları session state'e kaydet
        st.session_state.results = {
            'best_path': result['best_path'],
            'best_distance': result['best_distance'],
            'convergence_history': result['convergence_history'],
            'num_ants': num_ants,
            'num_iterations': num_iterations,
            'alpha': alpha,
            'beta': beta,
            'evaporation_rate': evaporation_rate
        }
        
    except ValueError as e:
        st.error(f"Hata: {str(e)}")
        st.info("""
        **Çözüm:**
        1. `.streamlit/secrets.toml` dosyasına Google Maps API anahtarınızı ekleyin:
           ```
           GOOGLE_MAPS_API_KEY = "your_api_key_here"
           ```
        2. Veya `.env` dosyasına ekleyin:
           ```
           GOOGLE_MAPS_API_KEY=your_api_key_here
           ```
        """)
    
    except Exception as e:
        st.error(f"Beklenmeyen bir hata oluştu: {str(e)}")
        st.exception(e)

# Sonuçları göster (session state'ten)
if st.session_state.results is not None:
    st.subheader("Optimizasyon Sonuçları")
    
    best_path = st.session_state.results['best_path']
    best_distance = st.session_state.results['best_distance']
    convergence_history = st.session_state.results['convergence_history']
    pond_names = st.session_state.pond_names
    
    # Rota bilgisi
    st.success(f"En kısa rota bulundu: **{best_distance:.2f} km**")
    
    # Rota metni
    path_text = create_path_text(pond_names, best_path, best_distance)
    st.text_area("Rota Detayları", path_text, height=100, key="route_details")
    
    # Görselleştirmeler
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Harita Görünümü")
        route_map = create_route_map(ponds_data, best_path, pond_names, best_distance)
        try:
            from streamlit_folium import st_folium
            st_folium(route_map, width=700, height=500, key="route_map")
        except ImportError:
            # Fallback to HTML if streamlit-folium is not available
            st.components.v1.html(route_map._repr_html_(), height=500, key="route_map_html")
    
    with col2:
        st.subheader("Yakınsama Grafiği")
        convergence_fig = create_convergence_plot(convergence_history)
        st.plotly_chart(convergence_fig, width='stretch', key="convergence_chart")
    
    # İstatistikler
    st.subheader("İstatistikler")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Toplam Mesafe", f"{best_distance:.2f} km")
    
    with col2:
        st.metric("Ziyaret Edilen Gölet", f"{len(best_path)}")
    
    with col3:
        initial_distance = convergence_history[0] if convergence_history else best_distance
        improvement = ((initial_distance - best_distance) / initial_distance) * 100
        st.metric("İyileşme", f"{improvement:.2f}%")
    
    with col4:
        st.metric("İterasyon", f"{st.session_state.results['num_iterations']}")
    
    # Sonuçları temizle butonu
    if st.button("Sonuçları Temizle", type="secondary"):
        st.session_state.results = None
        st.session_state.distance_matrix = None
        st.session_state.pond_names = None
        st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray;'>
    <p>Karınca Kolonisi Optimizasyonu (ACO) ile Yol Optimizasyonu</p>
    <p>Geliştirici: Mehmet Ertuğ TOMBUL | Öğrenci No: 2112721045</p>
</div>
""", unsafe_allow_html=True)

