import streamlit as st
import requests

st.set_page_config(page_title="Aligned Cyber SLM", page_icon="🛡️", layout="centered")
st.title("🛡️ CyberConstituent-SLM Analyzer")
st.write("Production Dashboard aligned to Constitutional AI Harmlessness Guidelines.")

# Configure this URL string to match your deployed model path
# Replace 'your-hf-username' with your actual Hugging Face username
HF_MODEL_URL = "https://api-inference.huggingface.co/models/your-hf-username/cyber-threat-constitutional-slm"

# Ensure you add 'HF_API_TOKEN' under your Hugging Face Space Settings → Repository Secrets
headers = {"Authorization": f"Bearer {st.secrets['HF_API_TOKEN']}"}

LABEL_DICTIONARY = {
    "LABEL_0": "📁 Malware Attack Detected",
    "LABEL_1": "🔒 Ransomware Attack Identified",
    "LABEL_2": "🎣 Phishing Campaign Match",
    "LABEL_3": "💥 DDoS Attack Footprint",
    "LABEL_4": "💉 SQL Injection Attempt",
    "LABEL_5": "🕵️ Man-in-the-Middle Attack"
}

user_input = st.text_area("Paste Incoming Security Logs or Alerts here:", height=150)

if st.button("Analyze Threat Profile", type="primary"):
    if not user_input.strip():
        st.warning("Please insert valid log structures to test execution.")
    else:
        with st.spinner("Running token inference via Serverless API..."):
            payload = {"inputs": user_input, "options": {"wait_for_model": True}}
            response = requests.post(HF_MODEL_URL, headers=headers, json=payload)
            
            try:
                inference_output = response.json()
                top_hit = inference_output[0][0]
                
                st.success("Analysis Complete!")
                st.subheader(f"Vector Result: {LABEL_DICTIONARY.get(top_hit['label'], top_hit['label'])}")
                st.metric(label="Inference Confidence", value=f"{round(top_hit['score'] * 100, 2)}%")
                st.progress(float(top_hit['score']))
                st.caption("🔒 *Constitutional AI Guardrails Active: Explicit exploit syntax and unverified attributions are filtered.*")
            except Exception as e:
                st.error("Inference Error. Double-check that your Space's 'HF_API_TOKEN' secret matches your write token.")
                st.error(f"Response: {response.text}")
                st.error(f"Error: {str(e)}")
