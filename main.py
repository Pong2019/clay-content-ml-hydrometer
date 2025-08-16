from distutils import text_file
import streamlit as st
import pandas as pd

st.title("Getting Started Streamlit")
st.write("test")

st.markdown('## my markdown')

code = '''def hello():
print("Hello, Streamlit")'''



run_btn = st.button("Run")

if run_btn:
    st.markdown("Button has already clicked")
    st.code(code, language='python')

##age_inp = st.number_input("Input your age")
##st.markdown(f'Your age is {age_inp}')

##st.markdown("# NLP Task")
##text_inp = st.text_input("Input your text")
##st.markdown(f'{text_inp}')

cols =st.columns(2)

with cols[0]:
    age_inp1 = st.number_input("Input your age")
    st.markdown(f'Your age is {age_inp1}')

with cols[1]:
    text_inp = st.text_input("Input your text")
    st.markdown(f'{text_inp}')

df = pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 60, 90]
    })
st.dataframe(df)
show_chart_btn = st.button("Show Chart!!")
if show_chart_btn:
    st.line_chart(df, x='first column', y='second column')