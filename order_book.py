class OrderBook:
    """A limit order book for a single asset.
    
    bids: dict mapping price -> total quantity resting at that price
    asks: dict mapping price -> total quantity resting at that price

    Orders at the same price are merged into one level, so queue order
    (time priority) is not tracked. Prices and quantities must be positive.
    Sides are labelled 'bids' and 'asks'."""
    
    def __init__(self):
        self.bids = {}
        self.asks = {}
    
    def add_order(self, side, price, qty):
        """Add qty at price on the given side, merging with any existing level.

        Raises ValueError if side is not 'bids' or 'asks', or if price or qty
        is not positive.
        """
        if side not in ('bids', 'asks'):
            raise ValueError(f'Side must be "bids" or "asks", got {side!r}')
        if price <= 0 or qty <= 0:
            raise ValueError(f'Price and qty must be positive, got price={price}, qty={qty}')
        chosen = self.bids if side == 'bids' else self.asks
        chosen[price] = chosen.get(price, 0) + qty

    def best_bid(self):
        """Returns highest bid made, raises ValueError if no bids"""
        if not self.bids:
            raise ValueError('No bids found in book')
        return max(self.bids)

    def best_ask(self):
        """Returns the lowest ask made, raises ValueError if no asks"""
        if not self.asks:
            raise ValueError('No asks found in book')
        return min(self.asks)

    def spread(self):
        """Calculates spread of OrderBook (best ask - best bid)"""
        best_ask, best_bid = self.best_ask(), self.best_bid()
        return best_ask - best_bid

    def mid_price(self):
        """Calculates mid price of OrderBook (best ask + best bid all over 2)"""
        best_ask, best_bid = self.best_ask(), self.best_bid()
        return (best_ask + best_bid) / 2

    def micro_price(self):
        """Calculates micro-price of OrderBook.
        
        Each best price weighted by opposite side's qty, so leans towards side with less volume"""
        best_ask, best_bid = self.best_ask(), self.best_bid()
        ask_qty = self.asks[best_ask]
        bid_qty = self.bids[best_bid]
        return (best_bid * ask_qty + best_ask * bid_qty) / (ask_qty + bid_qty)