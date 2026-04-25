import streamlit as st
import joblib
import numpy as np

# 1. Model ve Scaler'ı Yükleme
model = joblib.load('social_media_ads_svc_model.pkl')
scaler = joblib.load('social_media_ads_scaler.pkl')

# 2. Arayüz Tasarımı (Sidebar yerine merkezi yapı)
st.title("🎯 Sosyal Medya Reklam Etkileşimi Tahminleyici")
st.markdown("Kullanıcı yaş ve maaş bilgilerini girerek satın alma olasılığını tahmin edin.")

# 3. Kullanıcı Girişleri
age = st.slider("Kullanıcı Yaşı", 18, 65, 30)
salary = st.number_input("Tahmini Maaş (TL)", 15000, 150000, 50000)

# 4. Tahmin İşlemi
if st.button("Analiz Et"):
    input_data = np.array([[age, salary]])
    input_scaled = scaler.transform(input_data)
    
    prediction = model.predict(input_scaled)
    
    st.divider()
    if prediction[0] == 1:
        st.success("✅ Kullanıcı bu reklamla etkileşime girebilir (Potansiyel Müşteri).")
    else:
        st.warning("⚠️ Kullanıcı bu reklamla etkileşime girmeyebilir.")

# 5. İmza (En altta ve ortalı)
st.markdown("<br><br><br><hr>", unsafe_allow_html=True)
st.markdown(
    """
    <div style="text-align: center;">
        <p>👨‍💻 <b>Geliştirici: Serdar ÖNAL</b> | İnşaat Mühendisi | Yapay Zeka & Veri Bilimi Uygulayıcısı</p>
        <p style="font-size: 0.8em; color: gray;"><i>Bu çalışma, derin öğrenme yetkinliklerini geliştirmek amacıyla tasarlanmış bir pratik projesidir.</i></p>
    </div>
    """, 
    unsafe_allow_html=True
)