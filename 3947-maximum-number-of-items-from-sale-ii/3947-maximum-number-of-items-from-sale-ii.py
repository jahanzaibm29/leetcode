from collections import Counter
from typing import List


class Solution:

  def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
    min_price = min(price for _, price in items)
    max_factor = max(factor for factor, _ in items)

    freq = Counter(factor for factor, _ in items)

    # mult_count[f] = number of items whose factor is a multiple of f
    mult_count = [0] * (max_factor + 1)

    for f in range(1, max_factor + 1):
      if freq[f]:
        total = 0
        for mult in range(f, max_factor + 1, f):
          total += freq[mult]
        mult_count[f] = total

    # Collect bonus deals: (price, max_bonus_copies)
    deals = []
    threshold = 2 * min_price
    for factor, price in items:
      if price <= threshold:
        cap = mult_count[factor] - 1  # exclude self (i != j)
        if cap > 0:
          deals.append((price, cap))

    # Buy cheapest 2-for-1 deals first
    deals.sort(key=lambda x: x)

    ans = 0
    rem = budget
    for price, cap in deals:
      if rem < price:
        break
      take = min(cap, rem // price)
      ans += 2 * take
      rem -= take * price

    # Spend remaining budget on the cheapest item
    ans += rem // min_price
    return ans
