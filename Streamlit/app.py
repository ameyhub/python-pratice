

import streamlit as st
import pandas as pd
import numpy as np


### Title of the application
st.title("Hello Streamlit")

### Display a simple text
st.write("This is a simple text")

### Create a simple dataframe
df = pd.DataFrame({
    'first column' : [1,2,3,4,5],
    'second column': [6,7,8,9,10]
})

### Display the dataframe
st.write("Here is the dataframe")
st.write(df)

### Create a line chart

chart_data = pd.DataFrame(
    np.random.randn(90,4), columns=['a','b','c','d']
)

st.line_chart(chart_data)