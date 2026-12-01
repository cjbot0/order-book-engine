class OrderBook: #creates book
    def __init__(self):
        self.bids = {}
        self.asks = {}
    
    def add_order(self, side, price, qty):
        if side not in ('bids', 'asks'):
            raise ValueError('Neither a bid nor an ask was made')
        elif price <= 0:
            raise ValueError('Price is not greater than 0')
        elif qty <= 0:
            raise ValueError('Negative or no quantity of shares')
        if side == 'bids':
            chosen = self.bids
        else: 
            chosen = self.asks
        chosen[price] = chosen.get(price, 0) + qty

    def best_bid(self):
        if not self.bids :
            raise ValueError('No bids made')
        else: 
            best_bid = max(self.bids)
            return best_bid

    def best_ask(self):
        if not self.asks :
            raise ValueError('No asks made')
        else: 
            best_ask = min(self.asks)
            return best_ask

    def spread(self):
        best_ask = self.best_ask()
        best_bid = self.best_bid()
        spread = (best_ask) - (best_bid)
        return spread

    def mid_price(self):
        best_ask = self.best_ask()
        best_bid = self.best_bid()
        mid_price = (best_ask + best_bid) / 2
        return mid_price

    def micro_price(self):
        best_ask = self.best_ask()
        best_bid = self.best_bid()
        asks = self.asks
        bids = self.bids
        micro_price = (best_bid * asks[best_ask] + best_ask * bids[best_bid]) / (asks[best_ask] + bids[best_bid])
        return micro_price
    