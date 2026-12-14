import requests

stocks = ['AAPL','TSLA','WMT','HD','NVDA','MSFT']
resp = requests.get('http://localhost:8080/fetch?stocks={}'.format(','.join(stocks))).json()
print(resp)