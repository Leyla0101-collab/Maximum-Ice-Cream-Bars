from typing import List


class Solution:
    def maxIceCream(self, costs: List[int], coins: int) -> int:
        if not costs:
            return 0

        # 1. Find the maximum price to determine our frequency array size
        max_cost = max(costs)

        # 2. Build the frequency array (Counting Sort Bucket)
        freq = [0] * (max_cost + 1)
        for cost in costs:
            freq[cost] += 1

        ice_cream_count = 0

        # 3. Iterate through prices from cheapest ($1) to most expensive
        for price in range(1, max_cost + 1):
            # Skip if there are no ice cream bars at this price
            if freq[price] == 0:
                continue
            
            # If we can't afford even one bar at this price, we must stop
            if coins < price:
                break

            # Calculate how many bars at this price we can afford
            count_to_buy = min(freq[price], coins // price)

            # Total count and deduct the spent coins
            ice_cream_count += count_to_buy
            coins -= count_to_buy * price

        return ice_cream_count