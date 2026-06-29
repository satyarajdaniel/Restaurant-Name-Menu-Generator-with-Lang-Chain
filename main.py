from unittest import result
import streamlit as st
import  langchain_helper
st.title("Restaurant Name Generator")
cuisine = st.sidebar.selectbox("Pick a Cuisine", ("Indian", "Italian", "Mexican", "Arabic", "American"))

if cuisine:
    response = langchain_helper.generate_restaurant_name_and_items(cuisine)

    # Access AIMessage content directly
    restaurant_name = response['name'].content.strip('"')
    st.header(restaurant_name)

    # Convert menu text into a list of items
    menu_text = response['menu'].content
    menu_items = [line.strip() for line in menu_text.split("\n") if line.strip()]

    st.write("**Menu Items**")
    for item in menu_items:
        st.write("-", item)