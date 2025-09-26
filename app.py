import streamlit as st
import pandas as pd

st.title('Recruiting Analytics Dashboard')
df = pd.read_csv('data/candidates.csv')

col1, col2 = st.columns(2)
loc = col1.multiselect('Location', sorted(df['location'].unique()), default=list(df['location'].unique()))
role = col2.multiselect('Role', sorted(df['role'].unique()), default=list(df['role'].unique()))

f = df[df['location'].isin(loc) & df['role'].isin(role)]

st.subheader('Stage Counts')
st.bar_chart(f['stage'].value_counts())

st.subheader('Time-to-Stage (days)')
st.line_chart(f.groupby('stage')['days'].mean())

st.subheader('Raw Data')
st.dataframe(f)
