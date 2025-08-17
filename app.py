import streamlit as st
import os
from chain.chain import evaluate_cv_against_job

st.set_page_config(page_title="TalentMatch AI", page_icon="📄")

# Basic CSS
st.markdown("""
<style>
    .score-box {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        margin: 20px 0;
    }
</style>
""", unsafe_allow_html=True)

st.title("Pozisyon Uygunluk Analizi")

# PDF Load
uploaded_file = st.file_uploader("CV'nizi yükleyin (PDF)", type=['pdf'])

# URL access
job_url = st.text_input("LinkedIn üzerinden iş ilanı linkini girin")

# Analysis Button
if st.button("Analiz Yap", type="primary"):
    if uploaded_file and job_url:
        with st.spinner("Analiz yapılıyor..."):
            # Save File
            with open("temp_cv.pdf", "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            # Analysis
            result = evaluate_cv_against_job("temp_cv.pdf", job_url)
            os.remove("temp_cv.pdf")
            
            # Results
            st.markdown(f'''
            <div class="score-box">
                <h2>Puan: {result.fit_skor}/10</h2>
            </div>
            ''', unsafe_allow_html=True)
            
            st.subheader("Güçlü Yönler")
            for strength in result.guclu_yonler:
                st.write(f"• {strength}")
            
            st.subheader("Zayıf Yönler")
            for weakness in result.zayif_yonler:
                st.write(f"• {weakness}")
            
            st.subheader("Özet")
            st.write(result.ozet)
            
    else:
        st.error("PDF ve link gerekli!")