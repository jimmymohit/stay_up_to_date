# Two Sum

## Type

DSA

## Question

Given an array of integers `nums` and an integer `target`, return the indices of the two numbers such that they add up to `target`.

Assume exactly one valid answer exists, and you may not use the same element twice.

You can return the answer in any order.

## Example

Input:

```text
nums = [2, 7, 11, 15]
target = 9
```

Output:

```text
[0, 1]
```

## Constraints

- `2 <= len(nums)`
- values can be negative, zero, or positive
- exactly one solution exists

## Brute Force Idea

<!-- Fix: brute force must check index pairs, not just values in the array. -->
Check every pair of indices `(i, j)` where `i < j`.

If `nums[i] + nums[j] == target`, return `[i, j]`.

This works, but it checks too many pairs.


## Optimized Idea

<!-- Fix: use the standard complement approach because it is easier to reason about in interviews. -->
Use a hash map to store numbers already seen and their indices.

For each `num` at `index`:

1. compute `complement = target - num`
2. check whether `complement` already exists in the hash map
3. if yes, return `[seen[complement], index]`
4. if no, store `seen[num] = index`

This lets us find the answer in one pass.

## Why It Works

<!-- Fix: explain the exact logic, not just that a hash map is faster. -->
For every number, we know the exact value needed to reach the target.
Instead of scanning the rest of the array again, we check whether that needed value was already seen earlier.
The hash map gives expected `O(1)` lookup, so each element is processed once.

## Complexity

- Time: O(n)
- Space: O(n)

## Mistakes I Made

<!-- Fix: record concrete mistakes so this is useful for revision. -->
- I initially checked values instead of index pairs in the brute-force explanation.
- I stored `target - num` in the map, which works, but makes the reasoning less clear than storing `num -> index`.
- I did not clearly state that the optimized solution should return immediately after finding the pair.

## Revision Prompt

When should I replace nested loops with a hash map lookup?
