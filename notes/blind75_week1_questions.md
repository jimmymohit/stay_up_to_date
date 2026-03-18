# Blind 75 Week 1 Questions

Use these as your reference prompts while coding.

## 1. Two Sum

Given an array of integers `nums` and an integer `target`, return the indices of the two numbers such that they add up to `target`.

Assume exactly one valid answer exists, and you may not use the same element twice.

You can return the answer in any order.

### Example

```text
Input: nums = [2, 7, 11, 15], target = 9
Output: [0, 1]
```

### Constraints

- `2 <= len(nums)`
- values can be negative, zero, or positive
- exactly one solution exists

## 2. Best Time to Buy and Sell Stock

You are given an array `prices` where `prices[i]` is the price of a stock on day `i`.

Choose one day to buy one stock and a different future day to sell that stock.

Return the maximum profit you can achieve. If no profit is possible, return `0`.

### Example

```text
Input: prices = [7, 1, 5, 3, 6, 4]
Output: 5
Explanation: Buy on day 2 at price 1 and sell on day 5 at price 6.
```

### Constraints

- at least one price is present
- you must buy before you sell

## 3. Contains Duplicate

Given an integer array `nums`, return `true` if any value appears at least twice in the array, and return `false` if every element is distinct.

### Example

```text
Input: nums = [1, 2, 3, 1]
Output: true
```

### Constraints

- array may contain negative values
- array may contain repeated values

## 4. Product of Array Except Self

Given an integer array `nums`, return an array `answer` such that `answer[i]` is equal to the product of all elements of `nums` except `nums[i]`.

Do not use division.

Your solution should run in linear time.

### Example

```text
Input: nums = [1, 2, 3, 4]
Output: [24, 12, 8, 6]
```

### Constraints

- array length is at least 2
- think about zeros carefully
- linear time is required

## 5. Maximum Subarray

Given an integer array `nums`, find the contiguous subarray with the largest sum and return that sum.

### Example

```text
Input: nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
Output: 6
Explanation: The subarray [4, -1, 2, 1] has the largest sum.
```

### Constraints

- the subarray must be contiguous
- array can contain all negative numbers
