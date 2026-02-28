import streamlit as st
import pandas as pd
st.title("Crop Production Analysis Dashboard")
file = st.file_uploader("Upload Dataset in CSV format")
if file is not None:
    df = pd.read_csv(file)
    totalProduction = df['Production'].sum()/1e9
    st.metric("Total Production",f"{totalProduction:.2f}","Billions")
    totalArea = df['Area'].sum()/1e8
    st.metric("Total Area",f"{totalArea:.2f}","Millions")
    topstate = df.groupby('State_Name')['Production'].sum().sort_values(ascending=False).head(5)
    st.bar_chart(topstate)
    st.dataframe(df)