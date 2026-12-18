import time
import traceback

import streamlit as st

from src.database.db import register_voice
from src.pipelines.voice_pipeline import get_voice_embedding


def voice_register(student_data, val):
    name = student_data.get('name', 'your name') 
    
    st.write(
        'Record your voice for voice-only attendance saying: '
        f'"I am present, my name is {name}." '
        'AI will recognize your voice for attendance.'
    )

    audio_data = st.audio_input('Record your voice')
    bt = 'Register' if val == 'not_registered' else 'Update'

    if st.button(f'{bt} voice', width='stretch', type='primary'):

        if audio_data is None:
            st.error('No audio found! Try again.')
            return

        try:
            with st.spinner('Processing your audio'):
                audio_bytes = audio_data.read()
                std_id = student_data['student_id']
                voice_embedding = get_voice_embedding(audio_bytes)

                if voice_embedding is None:
                    st.error("Couldn't generate voice embedding!")
                    return

                response = register_voice(std_id, voice_embedding)

                if not response:
                    st.error("Couldn't register your voice! Try again.")
                    return

                # Update cached student data
                student_data['voice_embedding'] = voice_embedding
                st.session_state.student_data['voice_embedding'] = voice_embedding
                st.session_state.pop('voice_update', None)

                if val == 'not_registered':
                    st.success('Your voice is registered.')
                else:
                    st.success('Your voice is updated.')

                time.sleep(1)
                st.rerun()  # closes the dialog

        except Exception as e:
            st.error(f'Audio registration failed: {e}')
            traceback.print_exc()


def start_voice_update():
    st.session_state.voice_update = True


@st.dialog('Voice Registration')
def voice_registration_dialog(student_data):
    has_voice = student_data.get('voice_embedding') is not None

    if not has_voice:
        voice_register(student_data, 'not_registered')

    elif st.session_state.get('voice_update'):
        voice_register(student_data, 'update')

    else:
        st.info('You already have your voice registered!')

        b1, b2 = st.columns(2)

        with b1:
            if st.button('Got it!', type='secondary', width='stretch'):
                st.rerun()

        with b2:
            st.button(
                'Update your existing voice',
                type='secondary',
                width='stretch',
                on_click=start_voice_update,
            )