import streamlit as st
import google.generativeai as genai
import os

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="AI Lease Analyzer", page_icon="🏠")

# --- SIDEBAR (API KEY) ---
with st.sidebar:
    st.title("Settings")
    # This lets you paste the key in the browser so it's secure
    api_key = st.text_input("Enter Google API Key:", type="password")
    
    if api_key:
        genai.configure(api_key=api_key)
        st.success("API Key Saved!")

# --- MAIN APP ---
st.title("🏠 AI Lease Analyzer Tool")
st.write("Paste a lease agreement below to instantly extract key dates and costs.")

# The Input Box (Frontend)
user_text = st.text_area("Paste Lease Text Here:", height=150)

# The "Go" Button
if st.button("Analyze Lease"):
    if not api_key:
        st.error("Please enter your API Key in the sidebar first!")
    elif not user_text:
        st.warning("Please paste some lease text first.")
    else:
        # --- THE AI BRAIN (Backend) ---
        with st.spinner("Analyzing legal document..."):
            try:
                # 1. Select Model
                model = genai.GenerativeModel('gemini-2.5-flash')
                
                # 2. System Prompt
                system_prompt = f"""
                You are an expert Real Estate Lease Analyzer. 
                Extract key data from the text below.
                
                Output ONLY this format:
                --------------------------------
                💰 **Monthly Rent:** [Amount]
                📅 **Start Date:** [Date]
                🔚 **End Date:** [Date]
                ⚠️ **Key Warning:** [One sentence summary of penalties]
                --------------------------------
                
                Lease Text: "{user_text}"
                """
                
                # 3. Get Response
                response = model.generate_content(system_prompt)
                
                # 4. Show Result
                st.markdown("### 📋 Analysis Result")
                st.markdown(response.text)
                
            except Exception as e:
                st.error(f"Error: {e}")

# --- FOOTER ---
st.markdown("---")
st.caption("Built with Gemini 2.5 Flash & Streamlit")