import streamlit as st
import requests

st.title("📚 AI Learning Companion")

st.markdown("### 💡 Try these:")
st.write("- Create study plan for machine learning")
st.write("- Explain machine learning")
st.write("- Complete neural networks")
st.write("- Show progress")

# Ingest data
if st.button("Load Sample Data"):
    res = requests.post("http://127.0.0.1:8000/ingest")
    st.success(res.json()["message"])

# User input
query = st.text_input("Ask something")

if st.button("Ask"):
    if query.strip() == "":
        st.warning("Please enter a question")
    else:
        with st.spinner("Thinking..."):
            res = requests.post(
                "http://127.0.0.1:8000/ask",
                json={"question": query}
            )

            data = res.json()

            st.markdown("### 🤖 Answer:")
            st.success(data["response"])