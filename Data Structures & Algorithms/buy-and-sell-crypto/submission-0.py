class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_left_pos = 0
        profit = 0
        for cur_pos in range(len(prices)):
            if cur_pos == min_left_pos:
                continue
            elif prices[cur_pos] <= prices[min_left_pos]:
                min_left_pos = cur_pos
                continue
            elif prices[cur_pos] - prices[min_left_pos] > profit:
                profit = prices[cur_pos] - prices[min_left_pos]
        return profit
        