class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1:
            return 0
        dummy = 1
        current = prices[0]
        arr = []
        for i in range(1, len(prices)):
            current = min(prices[i], current)
            arr.append(current - prices[i])
        
        for nums in arr:
            dummy = min(dummy, nums)

        return dummy * -1