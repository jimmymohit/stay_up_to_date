"""Product of Array Except Self.

Implement:
1. a brute-force solution
2. an optimized prefix/suffix product solution
"""


def product_except_self_bruteforce(nums: list[int]) -> list[int]:
    """Return the product array using the brute-force approach."""
    pass


def product_except_self_optimized(nums: list[int]) -> list[int]:
    """Return the product array using the optimized approach."""
    pass


if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 4], [24, 12, 8, 6]),
        ([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0]),
    ]

    for nums, expected in test_cases:
        result = product_except_self_optimized(nums)
        print(f"nums={nums}, expected={expected}, got={result}")
