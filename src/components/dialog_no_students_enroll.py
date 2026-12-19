import streamlit as st
from src.database.db import enroll_student_to_subject
from src.database.config import supabase
from src.components.dialog_share_subject import share_subject_dialog
import time
import segno

import io

@st.dialog("Student Enrollment")
def no_enroll_students(subject_id):

    if "enroll_dialog_step" not in st.session_state:
        st.session_state.enroll_dialog_step = "warning"

    res = supabase.table('subjects').select('*').eq('subject_id', subject_id).execute()
    
    if not res.data:
        st.error("Subject details not found.")
        return

    subject = res.data[0]
    sub_name = subject['name']
    sub_code = subject['subject_code']

    if st.session_state.enroll_dialog_step == "warning":
        st.warning(f"**{sub_name}** (`{sub_code}`) doesn't have any students yet.")
        st.write("Invite your students to get started.")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button('Got it', use_container_width=True):
                st.session_state.attendance_images = []
                st.session_state.enroll_dialog_step = "warning"
                st.rerun() 
                
        with col2:
            if st.button('Invite Students', type='primary', use_container_width=True):
                st.session_state.attendance_images = []
                st.session_state.enroll_dialog_step = "share"
                st.rerun(scope="fragment")

    elif st.session_state.enroll_dialog_step == "share":
        share_subject_dialog(sub_name, sub_code)
        
        st.divider()
        if st.button("Done", type="primary", use_container_width=True):
            st.session_state.enroll_dialog_step = "warning"
            st.rerun() 


def share_subject_dialog(subject_name, subject_code):
    app_domain = "snapclass-main.streamlit.app"
    join_url = f"{app_domain}/?join-code={subject_code}"

    st.header("Scan to Join")

    qr = segno.make(join_url)

    out = io.BytesIO()

    qr.save(out, kind='png', scale=10, border=1)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown('### Copy Link')
        st.code(join_url, language="text")
        st.code(subject_code, language="text")
        st.info('Copy this link to share on Whatsapp or Email')

    with col2:
        st.markdown('### Scan to Join')
        st.image(out.getvalue(), caption='QRCODE for class joining')