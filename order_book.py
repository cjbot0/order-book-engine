class OrderBook: #creates book
    def __init__(self):
        self.bids = {}
        self.asks = {}
    
    def add_order(self, side, price, qty):
        if side not in ('bids', 'asks'):
            raise ValueError('Neither a bid nor an ask was made')
        if price <= 0 or qty <= 0:
            raise ValueError('Price is not greater than 0, or no real shares')
        chosen = self.bids if side == 'bids' else self.asks
        chosen[price] = chosen.get(price, 0) + qty

    def best_bid(self):
        if not self.bids:
            raise ValueError('No bids found in book') 
        return max(self.bids)

    def best_ask(self):
        if not self.asks:
            raise ValueError('No asks found in book')
        return min(self.asks)

    def spread(self):
        best_ask, best_bid = self.best_ask(), self.best_bid()
        return best_ask - best_bid

    def mid_price(self):
        best_ask, best_bid = self.best_ask(), self.best_bid()
        return (best_ask + best_bid) / 2

    def micro_price(self):
        best_ask, best_bid = self.best_ask(), self.best_bid()
        ask_qty = self.asks[best_ask]
        bid_qty = self.bids[best_bid]
        return (best_bid * ask_qty + best_ask * bid_qty) / (ask_qty + bid_qty)