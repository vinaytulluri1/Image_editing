import streamlit as st
import cv2
st.title("Machine learning")
st.write("Hello World")

st.write("Deep Learning")
st.write("Artificial Intelligence")
st.write("New update")
#a = st.number_input("Enter a number")
img  = cv2.imread("1.jpeg")
st.image(img)
st.write("Resize it")
height = st.slider("select the height",100,500)
width = st.slider("select the width",100,500)
img1 = cv2.resize(img,(height,width))
st.image(img1)