# app.py
import streamlit as st
import pandas as pd
from datetime import datetime
from scraper import scrape_all

st.set_page_config(
    page_title="🕸️ Multi Web Scraper",
    page_icon="📰",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .news-card {
        background-color: #1e242c;
        padding: 18px;
        border-radius: 12px;
        margin-bottom: 16px;
        border: 1px solid #334155;
    }
    .news-title {color: #60a5fa; font-size: 1.25rem; font-weight: 600;}
    .news-source {color: #94a3b8; font-size: 0.9rem;}
    .stButton>button {border-radius: 8px;}
</style>
""", unsafe_allow_html=True)

st.title("🕸️ **Multi Web Scraper Indonesia**")
st.markdown("Ambil berita terbaru dari **5 portal** sekaligus dengan tampilan keren")

sources_list = [
    "Detik.com (Terpopuler)",
    "Kompas.com",
    "CNN Indonesia",
    "CNBC Indonesia",
    "Liputan6.com"
]

with st.sidebar:
    st.header("⚙️ Pengaturan")
    selected_sources = st.multiselect(
        "Pilih Sumber Berita",
        options=sources_list,
        default=sources_list[:3]
    )
    
    limit = st.slider("Jumlah artikel per sumber", min_value=3, max_value=15, value=7)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🚀 Scrape Sekarang", type="primary"):
            st.session_state.run = True
    with col2:
        if st.button("🔄 Refresh"):
            st.session_state.run = True

# Jalankan scraping
if st.session_state.get('run', False):
    articles = scrape_all(selected_sources, limit)
    
    if articles:
        df = pd.DataFrame(articles)
        
        st.success(f"✅ Berhasil mengambil **{len(articles)}** artikel dari {len(selected_sources)} sumber!")
        
        # Tampilan Card Keren
        st.subheader("📰 Hasil Berita")
        cols = st.columns(2)
        for idx, row in df.iterrows():
            with cols[idx % 2]:
                st.markdown(f"""
                <div class="news-card">
                    <div class="news-source">📍 {row['Sumber']} • {row['Waktu']}</div>
                    <div class="news-title">{row['Judul']}</div>
                    <a href="{row['Link']}" target="_blank">Baca Selengkapnya →</a>
                </div>
                """, unsafe_allow_html=True)
        
        # Tabel + Download
        st.subheader("📊 Data Tabel")
        st.dataframe(df, use_container_width=True)
        
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download sebagai CSV",
            data=csv,
            file_name=f"berita_scraped_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
            mime="text/csv"
        )
    else:
        st.error("❌ Gagal mengambil data. Coba lagi atau kurangi jumlah artikel.")

st.caption("⚠️ Untuk keperluan edukasi & pribadi saja. Web scraping dapat melanggar ToS situs tertentu.")