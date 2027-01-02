# Maximum Subarray (Medium)
# https://leetcode.com/problems/maximum-subarray/
# Idea: at each number, keep the current sum or start again from this number (Kadane's algorithm)
# Time: O(n)   one loop
# Space: O(1)  only two variables
# Redo on: 2027-01-12


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current_sum = 0
        max_sum = float("-inf")  # not 0, because all the numbers can be negative

        for n in nums:
            current_sum += n

            if n > current_sum:  # what I had before was negative: start again
                current_sum = n

            max_sum = max(current_sum, max_sum)

        return max_sum


if __name__ == "__main__":
    tests = [
        ("example 1", [-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
        ("example 2, one number", [1], 1),
        ("example 3", [5, 4, -1, 7, 8], 23),
        ("all negative", [-3, -1, -2], -1),
        ("one negative", [-5], -5),
        ("all zeros", [0, 0, 0], 0),
        ("start again after a big loss", [8, -19, 5, -4, 20], 21),
        ("a small loss is worth it", [3, -1, 4], 6),
        ("best is at the start", [5, -10, 3], 5),
        ("zero is the best", [-1, 0, -2], 0),
        ("very long", [1] * 100_000, 100_000),
    ]

    sol = Solution()
    for name, nums, expected in tests:
        result = sol.maxSubArray(nums)
        print("OK " if result == expected else "BAD", name, "->", result, f"(expected {expected})")
