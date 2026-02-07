import streamlit as st
from model import load_model
from inference import generate_response

st.set_page_config(page_title="EdgeCare", layout="wide")

st.title("EdgeCare")
st.caption("Offline, privacy-first clinical assistant powered by MedGemma")

@st.cache_resource
def load():
    return load_model()

tokenizer, model = load()

note = st.text_area(
    "Enter clinical note",
    height=200,
    placeholder="e.g. 45-year-old male with cough and fever for 5 days..."
)

if st.button("Generate"):
    if not note.strip():
        st.warning("Please enter a clinical note.")
    else:
        with st.spinner("Running MedGemma locally (no internet required)..."):
            output = generate_response(note, tokenizer, model)
            st.text_area("Result", output, height=400)
