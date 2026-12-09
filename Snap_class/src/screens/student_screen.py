import streamlit as st
from src.components.header import header_dashboard
from src.components.footer import footer_dashboard
from src.ui.base_layout import style_base_layout, style_background_dashboard

from PIL import Image
import numpy as np

def student_screen():
     style_base_layout()
     style_background_dashboard()

     if 'student_login_type' not in st.session_state or st.session_state.student_login_type=="login":
          student_screen_login()
     elif st.session_state.student_login_type=="register":
          student_screen_register()

'''def login_student(student_username,student_pass):
    if not student_username or not student_pass:
        return False,"All fields are  required"
    try:
        teacher=teacher_login(student_username,student_pass)
        if teacher:
            st.session_state.user_role ='teacher'
            st.session_state.teacher_data = teacher
            st.session_state.is_logged_in = True
            return True,"Welcome back!"
        else:
            return False,"Invalid username or password, please try again.."
    except Exception as e:
        return False,"Unexpected error has occured."'''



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
    
    photo_source=st.camera_input("Position your face in the center")
    if photo_source:
        img = np.array(Image.open(photo_source))
    
    footer_dashboard()




'''def register_student(student_username,student_name,student_pass,student_pass_confirm):
    if not student_username or not student_name or not student_pass:
        return False,"All fields are required."
    
    if check_teacher_exists(student_username):
        return False,"username alerady taken."
    
    if student_pass != student_pass_confirm:
        return False,"Password doesn't match."
    try:
        create_teacher(student_username,student_pass,student_name)
        return True, "Successfully Created! Login Now."
    except Exception as e:
        return False, "Unexpected error has occured."'''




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

    '''student_username = st.text_input("Enter username", placeholder='username')

    student_name = st.text_input("Enter name", placeholder='name')

    student_pass = st.text_input("Enter password", type='password', placeholder="Enter password")

    student_pass_confirm = st.text_input("Confirm your password", type='password', placeholder="Enter password")

    st.divider(gap='xsmall')

    btnc1, btnc2 = st.columns(2)

    with btnc1:
        if st.button('Register', type="primary", icon=':material/passkey:', width='stretch'):
            success,message= register_student(student_username,student_name,student_pass,student_pass_confirm)  
            if success:
                st.success(message)
                import time
                time.sleep(2)
                st.session_state.student_login_type= "login"
                st.rerun()
            else:
                st.error(message)


    with btnc2:
       if st.button('Login Instead', type="primary",icon=':material/passkey:', shortcut='control+enter', width='stretch'):
           st.session_state.student_login_type="login"
           st.rerun()'''
        
    footer_dashboard()

