
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:

        n = len(items)
        bonuses = []

        # Calculate free copies unlocked by each item
        for i in range(n):
            bonus = 0

            for j in range(n):
                if i != j and items[j][0] % items[i][0] == 0:
                    bonus += 1

            bonuses.append(bonus)

        # DP: maximum copies for each exact spending amount
        dp = [-float('inf')] * (budget + 1)
        dp[0] = 0

        for i in range(n):
            price = items[i][1]
            bonus = bonuses[i]

            ndp = dp.copy()

            for b in range(price, budget + 1):

                # Buy another copy of this item
                ndp[b] = max(ndp[b], ndp[b - price] + 1)

                # Buy the first copy of this item
                ndp[b] = max(ndp[b], dp[b - price] + 1 + bonus)

            dp = ndp

        return max(dp)
