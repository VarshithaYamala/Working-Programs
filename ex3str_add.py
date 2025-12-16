import streamlit as st
st.title ("Addition APP")
n1=st.number_input('enter a number here1')
n2=st.number_input('enter a number here2')
if st.button('ADD'):
    c=n1+n2
    st.success(f'the addition of {n1} & {n2} is: {c}')