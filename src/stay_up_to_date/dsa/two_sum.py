"""Two Sum.

Implement:
1. a brute-force solution
2. an optimized hash map solution
"""


def two_sum_bruteforce(nums: list[int], target: int) -> list[int]:
    """Return the matching indices using the brute-force approach."""
    pass


def two_sum_optimized(nums: list[int], target: int) -> list[int]:
    """Return the matching indices using the optimized approach."""
    pass

if __name__ == "__main__":
    test_cases = [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),
    ]

    for nums, target, expected in test_cases:
        result = two_sum_optimized(nums, target)
        print(f"nums={nums}, target={target}, expected={expected}, got={result}")
