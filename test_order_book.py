from order_book import OrderBook

def check(name, condition):
    print("pass" if condition else "FAIL", "-", name)

def raises(func, *args):
    # True if calling func(*args) raises a ValueError
    try:
        func(*args)
    except ValueError:
        return True
    return False

# --- stage 1: state and add_order ---
book = OrderBook()
check("new book: bids empty", book.bids == {})
check("new book: asks empty", book.asks == {})

book.add_order('bids', 99.98, 300)
check("bid stored", book.bids == {99.98: 300})

book.add_order('bids', 99.98, 100)
check("same price aggregates to one level", book.bids == {99.98: 400})

book.add_order('asks', 100.02, 100)
check("ask stored on ask side", book.asks == {100.02: 100})
check("ask not leaked into bids", 100.02 not in book.bids)

check("bad side rejected", raises(book.add_order, 'buy', 99.98, 10))
check("zero price rejected", raises(book.add_order, 'bids', 0, 10))
check("negative price rejected", raises(book.add_order, 'bids', -1, 10))
check("zero quantity rejected", raises(book.add_order, 'bids', 99.98, 0))
check("negative quantity rejected", raises(book.add_order, 'bids', 99.98, -5))
check("rejected orders changed nothing",
      book.bids == {99.98: 400} and book.asks == {100.02: 100})

other = OrderBook()
check("separate books are independent", other.bids == {} and other.asks == {})

def close(a, b):
    return abs(a - b) < 1e-9      # tolerance, because of float noise

def first_book():
    b = OrderBook()
    for price, qty in [(99.98, 300), (99.97, 500), (99.95, 200)]:
        b.add_order('bids', price, qty)
    for price, qty in [(100.02, 100), (100.03, 400), (100.05, 250)]:
        b.add_order('asks', price, qty)
    return b

# --- stage 2: best prices and metrics ---
empty = OrderBook()
check("empty book: best_bid raises", raises(empty.best_bid))
check("empty book: spread raises", raises(empty.spread))

b = first_book()
check("best bid / best ask", b.best_bid() == 99.98 and b.best_ask() == 100.02)
check("spread", close(b.spread(), 0.04))
check("mid", close(b.mid_price(), 100.0))
check("micro", close(b.micro_price(), 100.01))

b.add_order('bids', 99.98, 100)
check("aggregation: micro 100.012", close(b.micro_price(), 100.012))

b = first_book()
b.add_order('bids', 99.99, 50)
check("new best bid: spread 0.03", close(b.spread(), 0.03))
check("new best bid: mid 100.005", close(b.mid_price(), 100.005))
check("new best bid: micro 100.00", close(b.micro_price(), 100.0))

b2 = OrderBook()
b2.add_order('bids', 99.90, 100)
b2.add_order('bids', 99.89, 300)
b2.add_order('asks', 99.94, 400)
b2.add_order('asks', 99.95, 200)
check("second book: micro 99.908", close(b2.micro_price(), 99.908))

only_bids = OrderBook()
only_bids.add_order('bids', 99.98, 300)
check("only bids: best_ask raises", raises(only_bids.best_ask))