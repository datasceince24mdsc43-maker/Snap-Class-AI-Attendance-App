import streamlit as st
from src.database.db import get_subject,enroll_student_to_subject
from src.database.config import supabase
import time

def close_dialog():
    st.session_state.active_dialog = None


@st.dialog("Enroll in subject", on_dismiss=close_dialog)
def enroll_dialog():
    st.write("Enter the subject code provided by your teacher to enroll.")
    join_code = st.text_input('Subject Code', placeholder='Eg. CS101')
    
    if st.button("Enroll Now",type='primary',width='stretch'):
        if join_code:
            res=get_subject(join_code)
            if res:
                subject= res[0]
                student_id=st.session_state.student_data['student_id']

                check = supabase.table('subject_students').select('*').eq('subject_id', subject['subject_id']).eq('student_id', student_id).execute()
                if check.data:
                    st.warning('You are already enrolled in this program')
            
                else:
                    response = enroll_student_to_subject(
                student_id, subject['subject_id'])
                    if response:
                        st.success('Successfully enrolled!')

                        time.sleep(1)

                        # Close the dialog
                        st.session_state.active_dialog = None
                        st.rerun()
                    else:
                        st.error('Enrollment failed! Please try again.')
                        
            else:
                st.error('Invalid subject code!')
                
        else:
            st.warning('Please enter a subject code')
            