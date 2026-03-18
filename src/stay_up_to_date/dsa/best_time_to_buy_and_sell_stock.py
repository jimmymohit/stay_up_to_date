"""Best Time to Buy and Sell Stock.

Implement:
1. a brute-force solution
2. an optimized one-pass solution
"""


def max_profit_bruteforce(prices: list[int]) -> int:
    """Return the maximum profit using the brute-force approach."""
    # Lets go inside each list 
    res = 0
    for i in range(len(prices)):
        for j in range(i+1,len(prices)):
            res = max(res,prices[j]-prices[i])
    return res


def max_profit_optimized(prices: list[int]) -> int:
    """Return the maximum profit using the optimized approach."""
    '''
    1) Lets get the max first
    2) There is greater number exists from max ahead if yes keep substracting
    else move the indicator to next
    3) Store the max
    '''
    res = 0 
    min_price = prices[0]
    for i in range(1,len(prices)):
        if prices[i] < min_price:
            min_price = prices[i]
        else:
            res = max(res,prices[i]-min_price)
        
    return res


if __name__ == "__main__":
    test_cases = [
        ([7, 1, 5, 3, 6, 4], 5),
        ([7, 6, 4, 3, 1], 0),
        ([2, 4, 1], 2),
    ]

    for prices, expected in test_cases:
        result = max_profit_optimized(prices)
        print(f"prices={prices}, expected={expected}, got={result}")
