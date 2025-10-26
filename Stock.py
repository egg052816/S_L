# ---
# jupyter:
#   jupytext:
#     formats: ipynb,py:light
#     text_representation:
#       extension: .py
#       format_name: light
#       format_version: '1.5'
#       jupytext_version: 1.18.1
#   kernelspec:
#     display_name: Python 3 (ipykernel)
#     language: python
#     name: python3
# ---

import sys, platform
import numpy as np
import pandas as pd
import datetime as dt

print("Python :", sys.version)
print("Platform :", platform.platform())
print("Pandas :", pd.__version__)
print("Today :", dt.date.today())

import yfinance as yf

stock = input("Enter what stock U want to know: ").strip().upper()
if stock.isdigit():
    stock = stock + ".TW"
ticker = yf.Ticker(stock)
hist = ticker.history(period="6mo")
print(hist)

# +
import mplfinance as mpf
#畫K線

if hist.empty:
    print("No Stack Info.")
else:
    mpf.plot(hist, type='candle', style='charles', title=stock, volume=True)
    
# -

# !jupytext --sync "Stock.ipynb"

# !jupytext --set-formats "ipynb,py:light" "Stock.ipynb"


