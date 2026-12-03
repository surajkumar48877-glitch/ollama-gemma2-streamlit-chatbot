import streamlit as st
import pandas as pd

st.title("Hello, Streamlit!")
st.write(":streamlit: This is your first Streamlit app")
st.text("Let's get started")

# Conditional logic with widgets
name = st.text_input("Enter your name:")
if st.button("Greet"):
    st.success(f"Hello, {name}!")

# File upload
uploaded_file = st.file_uploader("Upload a CSV", type="csv")
if uploaded_file is not None:
   df = pd.read_csv(uploaded_file)
   st.dataframe(df)

st.header("This is a header")
st.subheader("This is a subheader")
st.markdown("**Bold**, *Italic*, `code`, [Link](https://streamlit.io)")
st.code("for i in range(5):\n    print(i)", language="python")

st.text_input("What is your name?")
st.text_area("Write something...")
st.number_input("Pick a number", min_value=0, max_value=100)
st.slider("Choose a range", min_value=0, max_value=100)
st.selectbox("Select a fruit", ["Apple", "Banana", "Mango"])
st.multiselect("Choose toppings", ["Cheese", "Tomato", "Olives"])
st.radio("Pick one", ["Option A", "Option B"])
st.checkbox("I agree to the terms")

option = st.radio("choose view",["show charts","show table"])
if option == "show charts":
    st.write("Chart would appear here")
else:
    st.write("Table would appear here")

with st.form("login_form"):
    username = st.text_input("username")
    password = st.text_input("password",type="password")
    submitted = st.form_submit("Logic")

    if submitted:
        st.sucess(f"welcome,{username}!")