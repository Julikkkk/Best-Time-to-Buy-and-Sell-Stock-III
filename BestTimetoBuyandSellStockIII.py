def maxProfit(prices):
    if not prices:
        return 0
    
    hold1 = sold1 = hold2 = sold2 = float('-inf')
    hold1 = -prices[0]
    sold1 = 0
    hold2 = float('-inf')
    sold2 = 0

    for p in prices:
        hold1 = max(hold1, -p)
        sold1 = max(sold1, hold1 + p)
        hold2 = max(hold2, sold1 - p)
        sold2 = max(sold2, hold2 + p)

    return max(0, sold1, sold2)
