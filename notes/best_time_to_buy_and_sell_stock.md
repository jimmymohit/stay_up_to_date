# Best Time to Buy and Sell Stock

## Type

DSA

## Question

You are given an array `prices` where `prices[i]` is the price of a stock on day `i`.

Choose one day to buy one stock and a different future day to sell that stock.

Return the maximum profit you can achieve. If no profit is possible, return `0`.

## Example

Input:

```text
prices = [7, 1, 5, 3, 6, 4]
```

Output:

```text
5
```

## Constraints

- at least one price is present
- you must buy before you sell

## Brute Force Idea

Check every possible buy day `i` and every possible sell day `j` where `j > i`.

For each pair, compute:

```text
prices[j] - prices[i]
```

Track the maximum profit seen so far.

This works because it tries every valid buy/sell combination, but it is slow.

## Optimized Idea

My current idea is to scan the array and try to keep track of a good buy point and a future sell point.

The correct optimized direction is:

- track the minimum price seen so far
- at each day, calculate profit if I sold today
- update the maximum profit

<!-- Fix: my current Python code does not implement this correctly yet. -->
<!-- Fix: the optimized solution should be a single left-to-right scan, not a max-based two-pointer loop. -->

## Why It Works

For any day, the best selling profit on that day depends on the cheapest buy price seen before it.

So instead of checking all earlier days again, I only need:

- the minimum price seen so far
- the best profit seen so far

That reduces repeated work and makes the solution linear.

## Complexity

- Time: `O(n^2)` for brute force, `O(n)` for optimized
- Space: `O(1)`

## Mistakes I Made

- I tried using `max(prices)` in the optimized version, but that does not help because the maximum price may occur before the buy day.
- I compared an index with a price value, which is logically incorrect.
- My loop condition can break or run incorrectly because `j` keeps increasing without proper bounds checking.
- I need to think in terms of `minimum price so far`, not `global maximum price`.

## Revision Prompt

How do I track the best buy point while scanning once?
