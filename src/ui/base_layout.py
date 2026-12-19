import streamlit as st


def style_background_home():
    st.markdown("""
                <style>

                    .stApp{
                            background: #FAF7F2 !important;
                            } 
                
                    .stApp div[data-testid="stColumn"]{
                    background-color:#99E472 !important;
                    padding:2.3rem !important;
                    border-radius: 5rem !important;
                    }
                </style>

                """, unsafe_allow_html=True)
    

def style_background_dashboard():
    st.markdown("""
                <style>

                    .stApp{
                            background: #FAF7F2 !important;
                            } 
                </style>

                """, unsafe_allow_html=True)
    
def style_base_layout():
    st.markdown("""
            <style>
                @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
                @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');
                #MainMenu, footer, header{
                        visibility: hidden;
                        }
                .block-container {
                padding-top:2.5rem !important;    
                    }
                h1{
                    font-family: 'Climate Crisis', sans-serif !important;
                    font-size: 3 rem !important;
                    line-height:1.3 1important;
                    margin-bottom:0rem !important;
                    letter-spacing: 0.2em !important;
                    color:#224624 !important;
                }
                h2{
                    font-family: 'Climate Crisis', sans-serif !important;
                    font-size: 1.9rem !important;
                    line-height:0.9 !important;
                    margin-bottom:0rem !important;
                    letter-spacing: 0.05em !important;
                    color:#224624 !important;
                }      
                h3, h4, p{
                    font-family: 'Outfit', sans-serif;    
                }
                
                button{
                    border-radius: 1.5rem !important;
                    background-color: #F15628 !important;
                    color: white !important;
                    padding: 10px 20px !important;
                    border: none !important;
                    transition: transform 0.25s ease-in-out !important;
                    }

                button[kind="secondary"]{
                    border-radius: 1.5rem !important;
                    background-color: #AE3535 !important;
                    color: white !important;
                    padding: 10px 20px !important;
                    border: none !important;
                    transition: transform 0.25s ease-in-out !important;
                    }

                button[kind="tertiary"]{
                    border-radius: 1.5rem !important;
                    background-color: #FE9666 !important;
                    color: white !important;
                    padding: 10px 20px !important;
                    border: none !important;
                    transition: transform 0.25s ease-in-out !important;
                    }

                button:hover{
                    transform :scale(1.05)}
            
            </style>

                """, unsafe_allow_html=True)