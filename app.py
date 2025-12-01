import locale
import streamlit as st
import geopandas as gpd
import matplotlib.pyplot as plt

locale.setlocale(locale.LC_ALL, "tr_TR.UTF-8")

st.set_page_config(page_title="Türkiye Haritası", layout="wide")
st.title("Türkiye Haritası - İl ve Komşu İl Görüntüleyici")

# Tanıtıcı açıklama
st.markdown("""
**Sinan Duman tarafından Sosyal Bilgiler dersi için hazırlanmıştır.**  
Bu uygulama, Türkiye’nin coğrafi ve idari yapısını görselleştirmenizi sağlar.  
Haritalar üzerinde etkileşimli olarak bölgeleri inceleyebilir ve eğitim amaçlı bilgiler edinebilirsiniz.
""")

st.markdown("""
mail: dumansinan18@gmail.com
""")

# GeoJSON dosyasını oku
try:
    geojson_path = "il_sinirlari.geojson" # source: https://ulasav.csb.gov.tr/dataset/a55b288f-c58d-413e-83ca-969ff88101ee/resource/72485e20-b3a1-4513-9e43-9419c3eb05d6/download/il_sinirlari.geojson
    gdf = gpd.read_file(geojson_path)
except Exception as e:
    st.error(f"GeoJSON dosyası okunamadı: {e}")
    st.stop()

# İl isim kolonunu bul
name_col = "feature_name"

cities_sorted = sorted(gdf[name_col].tolist(), key=locale.strxfrm)

secili_il = st.selectbox("Bir il seçin:", cities_sorted)

# Seçili ilin geometrisi
geom_il = gdf[gdf[name_col] == secili_il].iloc[0]

# Komşu illeri bul (geometrik olarak temas edenler)
komsular = gdf[gdf.geometry.touches(geom_il.geometry) | gdf.geometry.intersects(geom_il.geometry)]
komsular = komsular[komsular[name_col] != secili_il]
komsular_list = komsular[name_col].tolist()

st.subheader(f"📍 Seçili il: {secili_il}")
st.write(f"**Komşu iller:** {', '.join(komsular_list) if komsular_list else 'Yok'}")

# Harita çizimi
fig, ax = plt.subplots(figsize=(8, 8))
gdf.plot(ax=ax, color="#dddddd", edgecolor="black")

# Seçilen ili renklendir
gdf[gdf[name_col] == secili_il].plot(ax=ax, color="yellow", edgecolor="black")

# Komşuları renklendir
gdf[gdf[name_col].isin(komsular_list)].plot(ax=ax, color="orange", edgecolor="black")

ax.set_axis_off()

st.pyplot(fig)
