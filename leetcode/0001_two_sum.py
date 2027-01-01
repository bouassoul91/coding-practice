# Two Sum (Easy)
# https://leetcode.com/problems/two-sum/
# Idea: remember each number's position, then look up the one I need
# Time: O(n)   one loop, and each dictionary lookup is one step
# Space: O(n)  seen can hold every number
# Redo on: 2027-01-03


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen: dict[int, int] = {}  # number -> position

        for i, num in enumerate(nums):
            needed = target - num
            if needed in seen:
                return [seen[needed], i]

            seen[num] = i


if __name__ == "__main__":
    sol = Solution()

    print(sol.twoSum([2, 7, 11, 15], 9))  # [0, 1]
    print(sol.twoSum([3, 2, 4], 6))       # [1, 2]
    print(sol.twoSum([3, 3], 6))          # [0, 1]
