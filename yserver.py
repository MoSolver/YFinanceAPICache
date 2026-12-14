import yfinance as yf
from aiohttp import web 
import time
import asyncio

# Create Server Class
class Server:

    # Initialize constructor with host, port, and pause arguments
    def __init__(self, host='localhost', port=8080, pause=30):
        self.host = host
        self.port = port
        self.pause = pause * 60 # Ensure minutes are in seconds format

        # Unix Timestamp Function
        self.tstamp = lambda: int(time.time())

        # Holds api responses and timestamps to refresh
        self.cache = {}
        self.timer = {}

    # Fetch close prices from Yahoo Finance's API
    def rest_api(self, ticker):
        return yf.Ticker(ticker).history(period='1y')['Close'].values.tolist()

    # Start REST API Server
    def startServer(self):
        # Create an application
        app = web.Application()

        # Assign endpoint
        app.router.add_get('/fetch', self.fetch)

        # Start the application
        web.run_app(app, host=self.host, port=self.port)

    def fetch(self, request):
        # Fetch parameters from REST request
        params = dict(request.query)
        print('Fetching Stocks.....')

        # Ensure 'stocks' parameter has been passed through
        if 'stocks' in params.keys():

            # Split the stocks by a comma
            stocks = params['stocks'].split(',')

            # Loop through the stocks list
            for stock in stocks:

                # If stock has not been imported yet, import it
                if stock not in self.cache.keys():
                    self.cache[stock] = self.rest_api(stock) # Store stock api response
                    self.timer[stock] = self.tstamp()        # Store current timestamp
                    print(stock, ' has loaded')
                else:

                    # If stock has been imported and the time from initial import has exceeded pause rate
                    if self.tstamp() - self.timer[stock] > self.pause:
                        self.cache[stock] = self.rest_api(stock)       # Store stock api response
                        self.timer[stock] = self.tstamp()              # Store current timestamp
                        print(stock, ' has loaded')
        print('All stocks have been imported')

        # Return JSON object holding all of the imported stock prices
        return web.json_response(self.cache)

# Start the server
Server().startServer()
