import streamlit as st 
import pandas as pd
import ollama 
import time

def generate_recipe(ingredients):
    """Cleaner task for single-shot tasks."""
    response = ollama.generate(model="gemma2:2b", prompt="What to cook?")
    return response.response

def load_app():
    with st.form("ingredients"):
        ingredients = st.text_input("List of ingredients goes here")
        submit = st.form_submit_button("Cook")
    
    if submit:           # if the submit button is clicked
        msg = st.toast("Gathering ingredients...")
        time.sleep(2)
        msg = st.toast("Cooking...")
        time.sleep(2)
        msg = st.toast("Ready!", icon="🥞")
        time.sleep(2)
        st.write(generate_recipe(ingredients))

load_app()

        