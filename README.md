# Limit Order Book

A Python limit order book that stores resting bids and asks, and computes spread, mid-price, and micro-price.

## What it does

Stores resting buy orders (bids) and sell orders (asks) for a single asset as price levels, where each level holds the total quantity waiting at that price. Orders at the same price are merged into one level. From the best bid and best ask it computes the spread, the mid-price and the volume-weighted micro-price. Invalid input and empty sides raise a clear `ValueError`.

## Metrics

- **Spread:** Best ask minus best bid
- **Mid-price:** Halfway point between best bid and best ask, regardless of quantity of shares.
- **Micro-price:** Weights each best price by the opposite side's quantity. Then leans towards the side with lower volume to account for size imbalances. 

## Example

```python
from order_book import OrderBook

book = OrderBook()

book.add_order('bids', 99.98, 300)
book.add_order('bids', 99.97, 500)
book.add_order('bids', 99.95, 200)

book.add_order('asks', 100.02, 100)
book.add_order('asks', 100.03, 400)
book.add_order('asks', 100.05, 250)

print(round(book.spread(), 4), round(book.mid_price(), 4), round(book.micro_price(), 4))
```

Output (rounded): `0.04 100.0 100.01`

## How to run

```
python test_order_book.py
``` 

Tests that book is originally empty, that bids are stored, that prices are aggregated, that both sides are stored where they should be, that anything on the incorrect side is rejected, any non positive price or quantity is rejected, that rejections have no effect, that books are independent, that spread, micro price, and mid price are calculated correctly. All 25 checks pass.

## Design decisions

- **Aggregated price levels:** Groups all individual open orders at the exact same price and sums quantities into a single total volume per price point. This is done instead of tracking every individual order. However you lose queue priority and cannot cancel a single particular order.

- **Float prices:** This project uses floats and rounding differences could cause duplicate price levels for what a human sees as the same price. Real exchanges use integer ticks as computers cannot store most decimal prices exactly, and an order book needs exact equality for prices to be compared correctly.

- **Best price by scanning:**  `best_bid` and `best_ask` use `max` and `min` over every price level. This is simple and correct, but the cost grows with the number of levels. Real engines keep prices sorted or in a heap so the best price is available immediately. Not an issue for the small books used here.

## Limitations/Next Steps

No matching, no cancellation, no time priority. Rolling VWAP and a synthetic order stream are planned.