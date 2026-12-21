import yfinance as yf
import streamlit as st
import pandas as pd

st.write("""
# Stock Price analyzer

Stock **closing price** and **volume** of Google!

""")

tickerSymbol = 'GOOGL'
tickerData = yf.Ticker(tickerSymbol)
tickerDf = tickerData.history(start='2010-5-31', end='2020-5-30')

st.write("""## Closing Price
""")
st.line_chart(tickerDf.Close)
st.write("""## Volume
""")
st.line_chart(tickerDf.Volume)
