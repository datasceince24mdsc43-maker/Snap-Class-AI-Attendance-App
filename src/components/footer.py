import streamlit as st


def footer_home():
    logo_url = "https://lens.usercontent.google.com/banana?agsi=CpUBL2Zvb3RwcmludHMtcHJvZC1zZWFyY2gtYWltLWltYWdlcy1nYWlhLWNsb25lL2dsb2JhbDo6MDAwMDU1Y2ZlYzcwMDI2ZDowMDAwMDBlYjoxOmEwNWYzZTExZjg0MWQ4ZTY6MDAwMDU1Y2ZlYzcwMDI2ZDowMDAwMDJkYmI1NzAzMzY4OjAwMDY2MWU0MWVmNWY5YWYQAhgBIglpbWFnZS9wbmcqE0RhdGFfVGFsZXNfbG9nby5wbmc="
    
    st.markdown(f"""
        <div style="margin-top:2.5rem; display:flex; gap:6px; justify-content:center; items-align:center; padding:20px">
        <p style="font-weight:bold; color:#002050;"> Created with ❤️ by</p>  
        <img src='{logo_url}' style='max-height:32px' />
        </div>
                
                """, unsafe_allow_html=True)
    

def footer_dashboard():
    logo_url = "https://lens.usercontent.google.com/banana?agsi=CpUBL2Zvb3RwcmludHMtcHJvZC1zZWFyY2gtYWltLWltYWdlcy1nYWlhLWNsb25lL2dsb2JhbDo6MDAwMDU1Y2ZlYzcwMDI2ZDowMDAwMDBlYjoxOmEwNWYzZTExZjg0MWQ4ZTY6MDAwMDU1Y2ZlYzcwMDI2ZDowMDAwMDJkYmI1NzAzMzY4OjAwMDY2MWU0MWVmNWY5YWYQAhgBIglpbWFnZS9wbmcqE0RhdGFfVGFsZXNfbG9nby5wbmc="
    
    st.markdown(f"""
        <div style="margin-top:2rem; display:flex; gap:6px; justify-content:center; items-align:center">
        <p style="font-weight:bold; color:black;"> Created with ❤️ by</p>  
        <img src='{logo_url}' style='max-height:29px' />
        </div>
                
                """, unsafe_allow_html=True)