"""Streamlit app for generating structured educational content with Phi-3."""

from __future__ import annotations

import streamlit as st
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline


MODEL_NAME = "microsoft/Phi-3-mini-4k-instruct"


st.set_page_config(
    page_title="AI Educational Content Generator",
    page_icon="📚",
    layout="wide",
)


@st.cache_resource(show_spinner="Loading Phi-3 model... This can take a few minutes on first run.")
def load_generator():
    """Load the model once and reuse it across Streamlit reruns."""
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForCausalLM.from_pretrained(
        MODEL_NAME,
        device_map="auto",
        torch_dtype="auto",
        trust_remote_code=False,
    )
    return pipeline("text-generation", model=model, tokenizer=tokenizer)


def build_prompt(discipline: str, topic: str, level: str, goal: str, output_format: str) -> str:
    return f"""You are an educational content specialist helping college educators.

Create accurate, classroom-ready material using clear language and examples suited to the learner level. Align with the academic goal and Bloom's Taxonomy where appropriate. If a topic is ambiguous, state reasonable assumptions.

Discipline: {discipline}
Course or topic: {topic}
Learner level: {level}
Academic goal: {goal}

Use this output structure:
{output_format}
"""


st.title("AI Educational Content Generator")
st.write("Create structured teaching material for courses, lessons, and assessments.")

with st.sidebar:
    st.header("Educational context")
    discipline = st.text_input("Discipline", placeholder="e.g. Data Science")
    topic = st.text_input("Course or topic", placeholder="e.g. Support Vector Machines")
    learner_level = st.selectbox("Learner level", ["Undergraduate", "Postgraduate", "Diploma"])
    academic_goal = st.selectbox(
        "Academic goal", ["Concept clarity", "Assessment", "Engagement", "Revision"]
    )
    output_format = st.text_area(
        "Desired output structure",
        value="Learning outcomes, explanation, worked example, and 3 review questions",
        height=110,
    )

if st.button("Generate content", type="primary"):
    missing = [
        label
        for label, value in (
            ("Discipline", discipline),
            ("Course or topic", topic),
            ("Desired output structure", output_format),
        )
        if not value.strip()
    ]
    if missing:
        st.warning("Please complete: " + ", ".join(missing) + ".")
    else:
        try:
            generator = load_generator()
            result = generator(
                build_prompt(discipline.strip(), topic.strip(), learner_level, academic_goal, output_format.strip()),
                max_new_tokens=600,
                do_sample=False,
                return_full_text=False,
            )
            st.subheader("Generated educational content")
            st.markdown(result[0]["generated_text"].strip())
        except Exception as error:
            st.error("The model could not generate content. Check the setup instructions and try again.")
            with st.expander("Technical details"):
                st.code(str(error))

st.divider()
st.caption(f"Model: {MODEL_NAME} · Generated content should be reviewed by an educator.")
