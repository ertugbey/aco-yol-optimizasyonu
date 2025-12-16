"""
Ankara'daki Göletlerin Koordinat Verileri
Çevre Bakanlığı su numunesi toplama noktaları
"""

# Ankara'daki 10 gölet ve konumları
ANKARA_PONDS = {
    "Eymir Gölü": {"lat": 39.8250, "lng": 32.8250, "address": "Eymir Gölü, Ankara"},
    "Mogan Gölü": {"lat": 39.7667, "lng": 32.8000, "address": "Mogan Gölü, Gölbaşı, Ankara"},
    "Kurtboğazı Barajı": {"lat": 40.0167, "lng": 32.7333, "address": "Kurtboğazı Barajı, Ankara"},
    "Çubuk Barajı": {"lat": 40.1833, "lng": 32.9833, "address": "Çubuk Barajı, Ankara"},
    "Kesikköprü Barajı": {"lat": 39.6167, "lng": 33.0833, "address": "Kesikköprü Barajı, Ankara"},
    "Hirfanlı Barajı": {"lat": 39.3000, "lng": 33.5167, "address": "Hirfanlı Barajı, Kırşehir"},
    "Sarıyar Barajı": {"lat": 40.0167, "lng": 31.4167, "address": "Sarıyar Barajı, Ankara"},
    "Bayındır Barajı": {"lat": 39.9167, "lng": 32.7500, "address": "Bayındır Barajı, Ankara"},
    "Asartepe Barajı": {"lat": 39.8500, "lng": 32.9000, "address": "Asartepe Barajı, Ankara"},
    "Çamlıdere Barajı": {"lat": 40.4833, "lng": 32.4833, "address": "Çamlıdere Barajı, Ankara"}
}

def get_pond_names():
    """Gölet isimlerini listeler"""
    return list(ANKARA_PONDS.keys())

def get_pond_coordinates(pond_name):
    """Belirli bir göletin koordinatlarını döndürür"""
    return ANKARA_PONDS.get(pond_name, {})

def get_all_coordinates():
    """Tüm göletlerin koordinatlarını döndürür"""
    return ANKARA_PONDS

