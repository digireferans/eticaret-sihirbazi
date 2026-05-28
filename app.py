import streamlit as st
import openai
import requests
from bs4 import BeautifulSoup

# Sayfa Ayarları
st.set_page_config(page_title="E-Ticaret AI Sihirbazı", page_icon="🛍️", layout="centered")

# Başlık ve Açıklama
st.title("🛍️ E-Ticaret Ürün Açıklaması Sihirbazı")
st.subheader("Trendyol & Hepsiburada İçin SEO Uyumlu İçerik Üretici")
st.write("Ürün linkini girin veya ürün bilgilerini yazın; yapay zeka saniyeler içinde satışları artıracak açıklamaları ve reklam metinlerini hazırlasın.")

# Yan Panel: API Anahtarı Girişi (Müşteriler kendi anahtarını girebilir ya da sen sabitleyebilirsin)
with st.sidebar:
    st.header("⚙️ Ayarlar")
    api_key = st.text_input("OpenAI API Key (Anahtarınız):", type="password")
    st.info("Bu araç OpenAI GPT-4o altyapısını kullanır. API anahtarınız sunucularımızda saklanmaz.")

# Kullanıcı Giriş Alanları
url_input = st.text_input("Ürün Linki (Trendyol veya Hepsiburada):", placeholder="https://www.trendyol.com/...")
text_fallback = st.text_area("Veya Ürün Adı / Kısa Özellikleri (Alternatif):", placeholder="Örn: Siyah deri erkek cüzdanı, 6 kart bölmeli, hakiki deri.")

# İçerik Çekme Fonksiyonu (Basit Scraper)
def fetch_product_info(url):
    try:
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
        response = requests.get(url, headers=headers, timeout=5)
        if response.status_size == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            # Sayfa başlığını çek (Genelde ürün adı buradadır)
            title = soup.find('title').text if soup.find('title') else ""
            return title
    except:
        return None
    return None

# Sihirbazı Çalıştır Butonu
if st.button("✨ İçerikleri Oluştur", type="primary"):
    if not api_key:
        st.error("Lütfen yan panelden geçerli bir OpenAI API anahtarı girin.")
    elif not url_input and not text_fallback:
        st.warning("Lütfen bir ürün linki girin veya ürün özelliklerini yazın.")
    else:
        with st.spinner("Yapay zeka ürünü analiz ediyor ve metinleri sihirli bir şekilde hazırlıyor..."):
            
            # Ürün bilgisini belirle
            product_context = ""
            if url_input:
                scraped_title = fetch_product_info(url_input)
                if scraped_title:
                    product_context = f"Linkten çekilen ürün adı: {scraped_title}. "
            
            if text_fallback:
                product_context += f"Kullanıcı tarafından girilen özellikler: {text_fallback}"
                
            if not product_context and url_input:
                # Link engellendiyse kullanıcının manuel girdiği alanı zorunlu kıl
                product_context = f"Girilen Link: {url_input} (Not: Link korumalı olabilir, genel e-ticaret kurallarına göre optimize et.)"

            # Yapay Zekaya Gidecek Profesyonel Komut (Prompt)
            prompt = f"""
            Bir e-ticaret ve SEO uzmanı gibi davran. Sana verilen şu ürün bilgilerini kullanarak Trendyol ve Hepsiburada algoritmalarına tam uyumlu içerikler üret.
            Ürün Bilgisi: {product_context}
            
            Lütfen şu 3 formatta çıktı ver:
            1. **SEO Uyumlu Ürün Başlığı**: Tıklama oranını artıracak, anahtar kelime içeren 3 farklı başlık alternatifi.
            2. **Trendyol/Hepsiburada Ürün Açıklaması**: Zenginleştirilmiş, müşteriyi satın almaya ikna eden, maddeler halinde ürün özelliklerini listeleyen ve en çok aranan anahtar kelimeleri içeren profesyonel bir açıklama metni.
            3. **Sosyal Medya Reklam Metni**: Instagram veya TikTok reklamlarında kullanılabilecek, dikkat çekici, kancası (hook) olan ve harekete geçirici mesaj (CTA) içeren 1 adet reklam metni (uygun emojilerle birlikte).
            """

            try:
                # OpenAI API Çağrısı
                openai.api_key = api_key
                response = openai.ChatCompletion.create(
                    model="gpt-4o",
                    messages=[
                        {"role": "system", "content": "Sen profesyonel bir Türk e-ticaret metin yazarı ve SEO uzmanısın."},
                        {"role": "user", "content": prompt}
                    ]
                )
                
                result = response.choices[0].message.content
                
                # Sonuçları Ekranda Göster
                st.success("🎉 İçerikler Başarıyla Üretildi!")
                st.markdown("---")
                st.markdown(result)
                
            except Exception as e:
                st.error(f"Bir hata oluştu: {str(e)}. Lütfen API anahtarınızı kontrol edin.")