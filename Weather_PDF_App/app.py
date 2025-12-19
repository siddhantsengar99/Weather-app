import streamlit as st
from graph import process_query

st.title("Weather and PDF Query App")

st.write("Ask me about:")
st.write("- Weather in any city (e.g., 'weather in London')")
st.write("- Questions about Climate Change from the PDF")

query = st.text_input("Enter your question:")

if st.button("Submit"):
    if query:
        with st.spinner("Processing..."):
            answer = process_query(query)
            st.write("**Answer:**")
            st.write(answer)
    else:
        st.warning("Please enter a question!")