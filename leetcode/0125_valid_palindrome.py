# Valid Palindrome (Easy)
# https://leetcode.com/problems/valid-palindrome/
# Idea: keep only letters and digits in lowercase, then compare with the reversed string
# Time: O(n)   clean once, reverse once, compare once
# Space: O(n)  creates a clean string and a reversed copy
# Redo on: 2027-01-05
# See also: 0125_valid_palindrome.js (two pointers, O(1) extra space)


class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(x for x in s if x.isalnum()).lower()

        return s == s[::-1]


if __name__ == "__main__":
    sol = Solution()

    tests = [
        ("A man, a plan, a canal: Panama", True),
        ("race a car", False),
        (" ", True),
        ("0P", False),
        ("ab_a", True),
    ]

    for text, expected in tests:
        result = sol.isPalindrome(text)
        print("OK " if result == expected else "BAD", repr(text), result)
