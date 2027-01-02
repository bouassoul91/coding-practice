# Binary Search (Easy)
# https://leetcode.com/problems/binary-search/
# Idea: the list is sorted, so look at the middle and throw away the half that can't have the target
# Time: O(log n)  each round cuts the list in half
# Space: O(1)     only simple variables
# Redo on: 2027-01-09


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:  # <= because one number can still be left to check
            middle = left + (right - left) // 2

            if nums[middle] == target:
                return middle
            elif nums[middle] < target:
                left = middle + 1
            else:
                right = middle - 1

        return -1


if __name__ == "__main__":
    tests = [
        ("example 1", [-1, 0, 3, 5, 9, 12], 9, 4),
        ("example 2, not there", [-1, 0, 3, 5, 9, 12], 2, -1),
        ("one number, found", [5], 5, 0),
        ("one number, not found", [5], 3, -1),
        ("first position", [1, 2, 3, 4, 5], 1, 0),
        ("last position", [1, 2, 3, 4, 5], 5, 4),
        ("two numbers", [1, 3], 3, 1),
        ("bigger than everything", [1, 2, 3], 10, -1),
        ("smaller than everything", [1, 2, 3], -10, -1),
        ("very long list", list(range(1_000_000)), 999_999, 999_999),
    ]

    sol = Solution()
    for name, nums, target, expected in tests:
        result = sol.search(nums, target)
        print("OK " if result == expected else "BAD", name, "->", result, f"(expected {expected})")
