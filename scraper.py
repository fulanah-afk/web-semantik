# scraper.py
import requests
from bs4 import BeautifulSoup
import time
import streamlit as st

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36"
}

def scrape_detik(limit=8):
    """Scrape Detik.com - Terpopuler"""
    url = "https://www.detik.com/terpopuler"
    try:
        r = requests.get(url, headers=headers, timeout=12)
        soup = BeautifulSoup(r.text, 'html.parser')
        articles = []

        for item in soup.find_all('article', class_='list-content__item')[:limit]:
            title_tag = item.find('h3')
            title = title_tag.get_text(strip=True) if title_tag else "No Title"
            link = item.find('a')['href'] if item.find('a') else "#"
            date_tag = item.find('span', class_='list-content__date')
            waktu = date_tag.get_text(strip=True) if date_tag else ""

            articles.append({
                "Judul": title,
                "Link": link,
                "Waktu": waktu,
                "Sumber": "Detik.com"
            })
        return articles
    except Exception as e:
        st.warning(f"Detik gagal: {str(e)[:100]}")
        return []


def scrape_kompas(limit=8):
    """Scrape Kompas.com"""
    url = "https://www.kompas.com/"
    try:
        r = requests.get(url, headers=headers, timeout=12)
        soup = BeautifulSoup(r.text, 'html.parser')
        articles = []

        for item in soup.find_all('div', class_='article__list')[:limit]:
            a_tag = item.find('a')
            if not a_tag:
                continue
            title = a_tag.get_text(strip=True)
            link = a_tag['href'] if a_tag.has_attr('href') else "#"

            articles.append({
                "Judul": title,
                "Link": link,
                "Waktu": "",
                "Sumber": "Kompas.com"
            })
        return articles
    except:
        return []


def scrape_cnn(limit=8):
    """Scrape CNN Indonesia"""
    url = "https://www.cnnindonesia.com/"
    try:
        r = requests.get(url, headers=headers, timeout=12)
        soup = BeautifulSoup(r.text, 'html.parser')
        articles = []

        # Selector umum CNN Indonesia (bisa berubah)
        for item in soup.find_all(['article', 'div'], class_=lambda x: x and ('list' in x or 'article' in x))[:limit]:
            title_tag = item.find(['h2', 'h3', 'a'])
            if not title_tag:
                continue
            title = title_tag.get_text(strip=True)
            link = title_tag['href'] if title_tag.has_attr('href') else "#"
            if not title or len(title) < 10:
                continue

            articles.append({
                "Judul": title,
                "Link": link,
                "Waktu": "",
                "Sumber": "CNN Indonesia"
            })
        return articles[:limit]
    except:
        return []


def scrape_cnbc(limit=8):
    """Scrape CNBC Indonesia"""
    url = "https://www.cnbcindonesia.com/"
    try:
        r = requests.get(url, headers=headers, timeout=12)
        soup = BeautifulSoup(r.text, 'html.parser')
        articles = []

        for item in soup.find_all('div', class_=['article', 'list__item', 'swiper-slide'])[:limit]:
            title_tag = item.find(['h2', 'h3', 'a'])
            if not title_tag:
                continue
            title = title_tag.get_text(strip=True)
            link = title_tag['href'] if title_tag.has_attr('href') else "#"
            if len(title) < 15:
                continue

            articles.append({
                "Judul": title,
                "Link": link,
                "Waktu": "",
                "Sumber": "CNBC Indonesia"
            })
        return articles[:limit]
    except:
        return []


def scrape_liputan6(limit=8):
    """Scrape Liputan6.com"""
    url = "https://www.liputan6.com/"
    try:
        r = requests.get(url, headers=headers, timeout=12)
        soup = BeautifulSoup(r.text, 'html.parser')
        articles = []

        for item in soup.find_all(['article', 'div'], attrs={"class": lambda x: x and ('article' in str(x).lower() or 'latest' in str(x).lower())})[:limit]:
            title_tag = item.find(['h2', 'h3', 'a'])
            if not title_tag:
                continue
            title = title_tag.get_text(strip=True)
            link = title_tag['href'] if title_tag.has_attr('href') else "#"
            if len(title) < 15:
                continue

            articles.append({
                "Judul": title,
                "Link": link,
                "Waktu": "",
                "Sumber": "Liputan6.com"
            })
        return articles[:limit]
    except:
        return []


def scrape_all(selected_sources, limit=8):
    """Scrape semua sumber yang dipilih"""
    all_articles = []
    scrapers = {
        "Detik.com (Terpopuler)": scrape_detik,
        "Kompas.com": scrape_kompas,
        "CNN Indonesia": scrape_cnn,
        "CNBC Indonesia": scrape_cnbc,
        "Liputan6.com": scrape_liputan6
    }

    progress_bar = st.progress(0)
    for i, source in enumerate(selected_sources):
        with st.spinner(f"🔍 Scraping dari **{source}**..."):
            scraper_func = scrapers.get(source)
            if scraper_func:
                articles = scraper_func(limit)
                all_articles.extend(articles)
                time.sleep(1.2)   # Jeda agar tidak terlalu agresif

        progress_bar.progress((i + 1) / len(selected_sources))

    return all_articles