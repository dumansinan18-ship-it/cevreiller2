import streamlit as st
import geopandas as gpd
import matplotlib.pyplot as plt
import json

st.set_page_config(page_title="Türkiye Haritası", layout="wide")
st.title("Türkiye Haritası – İl ve Komşu İl Görüntüleyici")

# --- Komşu illeri JSON'dan yükle ---
try:
    with open("komsu_iller.json", "r", encoding="utf-8") as f:
        komsu_iller = json.load(f)
except Exception as e:
    st.error(f"komsu_iller.json yüklenemedi: {e}")
    st.stop()

# --- GeoJSON Harita dosyasını yükle ---
geojson_path = "turkiye.geojson"

try:
    gdf = gpd.read_file(geojson_path)
except Exception as e:
    st.error(f"GeoJSON dosyası okunamadı: {e}")
    st.stop()

# İl isim kolonunu bul
name_col = None
for col in gdf.columns:
    if "name" in col.lower() or "il" in col.lower():
        name_col = col
        break

if not name_col:
    st.error("İl isim kolonu bulunamadı!")
    st.stop()

# --- İl seçimi ---
secili_il = st.selectbox("Bir il seçin:", sorted(komsu_iller.keys()))

# JSON’daki komşular
komsular = komsu_iller.get(secili_il, [])

st.subheader(f"📍 Seçili il: {secili_il}")
st.write(f"**Komşu iller:** {', '.join(komsular) if komsular else 'Yok'}")

# --- Harita Çizimi ---
fig, ax = plt.subplots(figsize=(8, 8))
gdf.plot(ax=ax, color="#dddddd", edgecolor="black")

# Seçili ili renklendir
gdf[gdf[name_col] == secili_il].plot(ax=ax, color="yellow", edgecolor="black")

# Komşuları renklendir
if komsular:
    gdf[gdf[name_col].isin(komsular)].plot(ax=ax, color="orange", edgecolor="black")

ax.set_axis_off()
st.pyplot(fig)
