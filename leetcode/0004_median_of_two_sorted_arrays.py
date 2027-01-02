# Median of Two Sorted Arrays (Hard)
# https://leetcode.com/problems/median-of-two-sorted-arrays/
# Idea: merge the two sorted lists, and stop as soon as the middle is reached
# m, n = lengths of the two lists
# Time: O(m + n)   one loop over half of all the numbers
# Space: O(m + n)  the merged list holds half of all the numbers
# Redo on: 2027-01-12
# Next time: keep only the last two values to get O(1) space
# Later: the problem asks for O(log(m + n)), which needs a binary search


class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        merged_list = []
        i = 0
        j = 0

        m = len(nums1)
        n = len(nums2)
        middle_position = (m + n) // 2

        while i < m or j < n:
            if i < m and j < n:
                if nums1[i] < nums2[j]:
                    merged_list.append(nums1[i])
                    i += 1
                else:
                    merged_list.append(nums2[j])
                    j += 1
            elif i < m:
                merged_list.append(nums1[i])
                i += 1
            else:
                merged_list.append(nums2[j])
                j += 1

            if i + j == middle_position + 1:  # the middle is reached
                if (m + n) % 2 == 1:
                    return merged_list[middle_position]
                else:
                    return (merged_list[middle_position - 1] + merged_list[middle_position]) / 2

        return 0  # only if both lists are empty


if __name__ == "__main__":
    tests = [
        ("example 1, odd", [1, 3], [2], 2),
        ("example 2, even", [1, 2], [3, 4], 2.5),
        ("first one empty", [], [1], 1),
        ("second one empty", [2, 4], [], 3),
        ("all the same", [1, 1], [1, 1], 1),
        ("negative numbers", [-5, -1], [-3], -3),
        ("different lengths", [1, 2, 3], [100], 2.5),
        ("second list is smaller", [4, 5, 6], [1, 2, 3], 3.5),
        ("very long", list(range(100_000)), list(range(100_000, 200_000)), 99_999.5),
    ]

    sol = Solution()
    for name, a, b, expected in tests:
        result = sol.findMedianSortedArrays(a, b)
        print("OK " if result == expected else "BAD", name, "->", result, f"(expected {expected})")
