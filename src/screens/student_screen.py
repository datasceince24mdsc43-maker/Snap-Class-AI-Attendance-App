import streamlit as st
from src.components.header import header_dashboard
from src.components.footer import footer_dashboard
from src.ui.base_layout import style_base_layout, style_background_dashboard
from src.pipelines.face_pipeline import predict_attendance,get_face_embeddings
from src.pipelines.voice_pipeline import process_bulk_audio,get_voice_embedding
from src.database.db import get_all_students,create_student,get_student_subjects,get_student_attendance,unenroll_student_to_subject
from src.pipelines.face_pipeline import train_classifier
from src.components.dialog_enroll import enroll_dialog
from src.components.subject_card import subject_card
from src.components.dialog_voice_registration import voice_registration_dialog
from PIL import Image
import numpy as np
import time





def student_screen():
    
    style_background_dashboard()
    style_base_layout()


    if "student_data" in st.session_state:
        student_dashboard()
        return
    
    c1, c2 = st.columns(2, vertical_alignment='center', gap='xxlarge')
    with c1:
        header_dashboard()
    with c2:
        if st.button("Go back to Home", type='secondary', key='loginbackbtn', shortcut="control+backspace"):
            st.session_state['login_type'] = None
            st.rerun()

    st.header('Login using FaceID', text_alignment='center')
    st.space()
    st.space()
    
    show_registration = False
    photo_source = st.camera_input("Position your face in the center")

    if photo_source:
        img = np.array(Image.open(photo_source))

        with st.spinner('AI is scanning..'):
            detected, all_ids, num_faces = predict_attendance(img)

            if num_faces == 0:
                st.warning('Face not found!')
            elif num_faces >1:
                st.warning('Multiple faces found')
            else:
                if detected:
                    student_id = list(detected.keys())[0]
                    all_students = get_all_students()
                    student = next((s for s in all_students if s['student_id']==student_id), None)

                    if student:
                        st.session_state.is_logged_in = True
                        st.session_state.user_role = 'student'
                        st.session_state.student_data = student
                        st.toast(f'Welcome Back {student['name']}')
                        time.sleep(1)
                        st.rerun()
                else:
                    st.info('Face not recognized! You might be a new student!')
                    show_registration = True
    if show_registration:
        with st.container(border=True):
            st.header('Register new Profile')
            new_name = st.text_input("Enter your name", placeholder='E.g. Hamza Rizvi')

            st.subheader('Optional : Voice Enrollment')
            st.info("Enroll your for voice only attendance")


            audio_data = None

            try:
                audio_data = st.audio_input('Record a short phrase like I am present, My name is Akash.')
            except Exception:
                st.error('Audio Data failed!')

            if st.button('Create Account', type='primary'):
                if new_name:
                    with st.spinner('Creating profile..'):
                        img = np.array(Image.open(photo_source))
                        encodings= get_face_embeddings(img)
                        if encodings:
                            face_emb = encodings[0].tolist()

                            voice_emb = None
                            if audio_data:
                                voice_emb = get_voice_embedding(audio_data.read())

                            response_data = create_student(new_name, face_embedding=face_emb, voice_embedding=voice_emb)

                            if response_data:
                                train_classifier()
                                st.session_state.is_logged_in = True
                                st.session_state.user_role = 'student'
                                st.session_state.student_data = response_data[0]
                                st.toast(f'Profile Created! Hi {new_name}!')
                                time.sleep(1)
                                st.rerun()
                        else:
                            st.error('Couldnt capture your facial features for registration')

                else:
                    st.warning('Please enter your name!')


        
    footer_dashboard()




def student_dashboard():
    

    student_data=st.session_state.student_data
    student_id=student_data['student_id']
    col1,col2 = st.columns(2,gap="xxlarge",vertical_alignment='center')
    with col1:
        header_dashboard()
    with col2:
        st.subheader(f"""Welcome, {student_data['name']} """)
        if st.button("Logout", type='secondary', shortcut="control+backspace", key="loginbackbtn"):
            st.session_state["login_type"]= None
            st.session_state['is_logged_in'] = False
            del st.session_state.student_data
            st.rerun()

    st.space()

    c1,c2 = st.columns(2)
    with c1:
        st.header('Your Enrolled Subjects')
    with c2:
        if st.button('Enroll in Subject',type='primary',width='stretch'):
            enroll_dialog()
        if st.button('Register Voice',icon=":material/voice_selection:",type='primary',width='stretch'):               
            st.session_state.pop('voice_update', None)  
            voice_registration_dialog(student_data)


    st.divider()
    with st.spinner('Loading your enrolled subjects...'):
        subjects=get_student_subjects(student_id)
        logs= get_student_attendance(student_id)

        stats_map={}

        for log in logs:
            sid = log['subject_id']

            if sid not in stats_map:
                stats_map[sid]={'total_class':0,'attended':0}
            stats_map[sid]['total_class'] += 1
            
            if log['is_present']:
                stats_map[sid]['attended'] += 1


        cols =st.columns(2)
        for i , sub_node in enumerate(subjects):
            
            sub= sub_node['subjects']
            sid= sub['subject_id']

            stats= stats_map.get(sid, {'total_class':0,'attended':0})
            def unenroll_button():
                if st.button("Unenroll from tihs course", type='secondary', width='stretch', icon=':material/delete_forever:'):
                    unenroll_student_to_subject(student_id, sid)
                    st.toast(f'Unenrolled from {sub['name']} successfully!')
                    st.rerun()


            with cols[i%2]:
                subject_card(
                    name=sub['name'],
                    code=sub['subject_code'],
                    section=sub['section'],
                    stats=[
                        ('📅', 'Total classes', stats['total_class']),
                        ('✅', 'Attended', stats['attended']),
                    ],
                footer_callback=unenroll_button
                )

    footer_dashboard()




'''
def student_screen():
    style_base_layout()
     style_background_dashboard()
     if "student_data" in st.session_state:
        student_dashboard()
        return
     elif 'student_login_type' not in st.session_state or st.session_state.student_login_type=="login":
          student_screen_login()
     elif st.session_state.student_login_type=="register":
          student_screen_register()



def student_screen_login():
    col1,col2 = st.columns(2,gap="xxlarge",vertical_alignment='center',)
    with col1:
        header_dashboard()
    with col2:
        if st.button("Go back to Home", type='secondary', shortcut="control+backspace", key="loginbackbtn"):
            st.session_state["login_type"]= None
            st.rerun()

    st.header("Login using FaceID",text_alignment='center')
    st.space()
    st.space()
    show_registration=False
    photo_source=st.camera_input("Position your face in the center")
    st.space()
    btn1,btn2=st.columns(2)
    with btn1:
        if st.button('Login', type="primary",icon=':material/passkey:', shortcut='control+enter', width='stretch'):
            if photo_source:
                img = np.array(Image.open(photo_source))

                with st.spinner("AI is scanning"):
                    detected,all_ids,num_faces=predict_attendance(img)

                    if num_faces == 0:
                        st.warning("Face not found!")
                    elif num_faces>1:
                        st.warning ("Multiple faces found.")
                    else:
                        if detected:
                            student_id=list(detected.keys())[0]
                            all_students=get_all_students()
                            student= next((s for s in all_students if s["student_id"]==student_id),None)

                            if student:
                                st.session_state.is_logged_in=True
                                st.session_state.user_role='student'
                                st.session_state.student_data=student
                                st.toast(f"Welcome Back {student['name']}",icon="👋")
                                time.sleep(1)
                                st.rerun()
                        else:
                            st.info('Face not recognized! You might be a new student')
                            show_registration=True
            if show_registration:
                st.session_state.student_login_type=="register"
                st.rerun()

    with btn2:
        if st.button('Register Instead', type="primary", icon=':material/passkey:', width='stretch'):
            st.session_state.student_login_type="register"
            st.rerun()
    footer_dashboard()




def student_screen_register():
    col1,col2 = st.columns(2,gap="xxlarge",vertical_alignment='center')
    with col1:
        header_dashboard()
    with col2:
        if st.button("Go back to Home", type='secondary', shortcut="control+backspace", key="loginbackbtn"):
            st.session_state["login_type"]= None
            st.rerun()

    st.header("Register your student profile",text_alignment="center",width="content")
    st.space()
    st.space()
    
    student_name = st.text_input("Enter name", placeholder='Virat Kohli')

    st.subheader("Take Photo to Register")
    photo_source=st.camera_input("Position your face in the center")

    if photo_source:
        img = np.array(Image.open(photo_source))

        with st.spinner("AI is scanning"):

            face_encoding = get_face_embeddings(img)

            if len(face_encoding) == 0:
                st.warning("Face not found!")

            elif len(face_encoding) > 1:
                st.warning("Multiple faces found.")

            else:
                face_emb = face_encoding[0].tolist()
                st.success("Your Image saved..")
                                    

    st.subheader("Optional: Voice Enrollment")
    st.info("Enroll yourself for voice only attendance")

    audio_data=None
    try:
        audio_data = st.audio_input(
        "Record a short phrase like I am present, My name is Virat."
    )
        voice_emb=None
        if audio_data:
            with st.spinner('Audio is processing..'):

                voice_emb = get_voice_embedding(audio_data.read())

                if voice_emb is None or len(voice_emb) == 0:
                    st.warning("No audio found!")

                else:
                    st.success("Your Audio Saved..")

    except Exception as e:
        st.error(f'Audio recording failed: {e}')
        
    st.divider(gap='xsmall')

    btnc1, btnc2 = st.columns(2)

    with btnc1:
        if st.button('Create Account', type='primary', icon=':material/passkey:', width='stretch'):
            if student_name:
                with st.spinner('Creating profile..'):
                    if face_emb:
                        response_data = create_student(student_name, face_embedding=face_emb, voice_embedding=voice_emb)

                        if response_data:
                            train_classifier()
                            st.session_state.is_logged_in = True
                            st.session_state.user_role = 'student'
                            st.session_state.student_data = response_data[0]
                            st.toast(f'Profile Created! Hi {student_name}!')
                            time.sleep(1)
                            st.session_state.student_login_type="login"
                            st.rerun()
                    else:
                        st.error('Couldnt capture your facial features for registration')
 
            else:
                st.warning('Please enter your name!')

    with btnc2:
       if st.button('Login Instead', type="primary",icon=':material/passkey:', shortcut='control+enter', width='stretch'):
           st.session_state.student_login_type="login"
           st.rerun()
        
    footer_dashboard()'''

