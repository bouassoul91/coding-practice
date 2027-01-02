# Palindrome Number (Easy)
# https://leetcode.com/problems/palindrome-number/
# Idea: split the number into digits, then compare the first with the last, moving to the middle
# n = number of digits
# Time: O(n)   one loop over half of the digits
# Space: O(n)  one list with all the digits
# Redo on: 2027-01-10
# Next time: solve it without turning the number into text, using % 10 and // 10


class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        digits = [int(d) for d in str(x)]

        for i in range(len(digits) // 2):
            if digits[i] != digits[len(digits) - 1 - i]:
                return False

        return True


if __name__ == "__main__":
    tests = [
        ("example 1", 121, True),
        ("example 2, negative", -121, False),
        ("example 3, ends with 0", 10, False),
        ("zero", 0, True),
        ("one digit", 7, True),
        ("even number of digits", 1221, True),
        ("odd number of digits", 12321, True),
        ("different in the middle", 1231, False),
        ("zeros inside", 1001, True),
    ]

    sol = Solution()
    for name, x, expected in tests:
        result = sol.isPalindrome(x)
        print("OK " if result == expected else "BAD", name, "->", result, f"(expected {expected})")
