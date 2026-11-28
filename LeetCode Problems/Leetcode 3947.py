class Solution(object):
    def maximumSaleItems(self, items, budget):
        n = len(items)

       
        freq = [0] * (n + 1)
        min_price = float('inf')

        for factor, price in items:
            freq[factor] += 1
            min_price = min(min_price, price)

        
        gain = [0] * (n + 1)

        for f in range(1, n + 1):
            for j in range(f, n + 1, f):
                gain[f] += freq[j]

            gain[f] -= 1  

        
        candidates = []

        for factor, price in items:
            if gain[factor] > 0 and price < 2 * min_price:
                candidates.append((price, gain[factor]))

        
        candidates.sort()

        ans = 0

        for price, count in candidates:
            take = min(count, budget // price)

            ans += take * 2
            budget -= take * price

        
        ans += budget // min_price

        return ans

        
