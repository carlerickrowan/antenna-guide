import streamlit as st
from datetime import datetime

# --- Page Setup ---
st.set_page_config(page_title="SKU Antenna Selector", page_icon="📦")
st.title("📡 Antenna SKU Selector")
st.write("Select the specifications below to generate the recommended SKUs.")

# Helper to format SKU results
def show_recommendation(skus):
    st.success(f"### ✅ Recommended SKUs:\n{skus}")
    
    # Prepare text for download
    report_content = f"""ANTENNA SELECTION REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}
-------------------------------------------
SKUs Found: {skus}
-------------------------------------------
If this is not the antenna you expected, you can try again or contact us for assistance.
"""
    st.download_button(
        label="📥 Download SKU List (.txt)",
        data=report_content,
        file_name="antenna_skus.txt",
        mime="text/plain"
    )

# --- Selection Logic ---

# 1. Main Category
category = st.selectbox("1. Select Environment:", ["-", "Indoor", "Outdoor"])

if category == "Indoor":
    # 1.1 Indoor Type
    indoor_type = st.selectbox("2. Select Type:", ["-", "Rubber Ducky", "PCB", "Skip (All Indoor)"])
    
    if indoor_type == "Rubber Ducky":
        freq = st.selectbox("3. Select Frequency:", ["-", "8xx Mhz", "9xx Mhz", "2.4 Ghz", "Skip (All Frequencies)"])
        if freq != "-":
            show_recommendation("SKU 10001, SKU 10002")

    elif indoor_type == "PCB":
        conn = st.selectbox("3. Select Connector:", ["-", "MHF1 U.FL IPEX", "MHF4 Smaller IPEX", "Skip (All Connectors)"])
        if conn != "-":
            freq_pcb = st.selectbox("4. Select Frequency:", ["-", "8xx Mhz", "9xx Mhz", "2.4 Ghz", "Skip (All Frequencies)"])
            if freq_pcb != "-":
                show_recommendation("SKU 10001, SKU 10002")
                
    elif indoor_type == "Skip (All Indoor)":
        show_recommendation("SKU 10001, SKU 10002 (All Indoor Catalog)")

elif category == "Outdoor":
    # 1.2 Outdoor Application
    outdoor_app = st.selectbox("2. Select Application:", ["-", "LoRa", "Cellular", "WiFi", "GPS"])
    
    if outdoor_app == "LoRa":
        lora_type = st.selectbox("3. Select Pattern:", ["-", "Directional", "Omni Directional", "Skip"])
        
        if lora_type == "Directional":
            show_recommendation("SKU 10001, SKU 10002")
            
        elif lora_type == "Omni Directional":
            gain = st.selectbox("4. Select Gain:", ["-", "3.0 dBi", "5.0 dBi", "5.8 dBi", "8.0 dBi"])
            if gain != "-":
                show_recommendation("SKU 10001, SKU 10002")
                
        elif lora_type == "Skip":
            lora_range = st.selectbox("4. Select based on Range:", ["-", "Standard Range", "Long Range"])
            if lora_range == "Standard Range":
                gain_std = st.selectbox("5. Select Standard Gain:", ["-", "3.0 dBi", "5.0 dBi", "5.8 dBi"])
                if gain_std != "-":
                    show_recommendation("SKU 10001, SKU 10002")
            elif lora_range == "Long Range":
                gain_long = st.selectbox("5. Select Long Range Gain:", ["-", "8.0 dBi", "12.0 dBi"])
                if gain_long != "-":
                    show_recommendation("SKU 10001, SKU 10002")

    elif outdoor_app in ["Cellular", "WiFi", "GPS"]:
        show_recommendation("SKU 10001, SKU 10002")

# --- Footer ---
if category != "-":
    st.divider()
    st.caption("If this is not the antenna you expect, you can try again or contact us to assist you further.")
