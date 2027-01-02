# Second Largest Digit in a String (Easy)
# https://leetcode.com/problems/second-largest-digit-in-a-string/
# Idea: keep the different digits in a set, sort them, and take the second from the end
# Time: O(n)   one pass through s, then sort at most 10 digits
# Space: O(1)  the set holds at most 10 digits
# Redo on: 2027-01-10
# Next time: solve it without sorting, in one loop


class Solution:
    def secondHighest(self, s: str) -> int:
        digits = sorted(set(char for char in s if char.isdigit()))

        if len(digits) <= 1:
            return -1

        return int(digits[-2])


if __name__ == "__main__":
    tests = [
        ("example 1", "dfa12321afd", 2),
        ("example 2, same digit", "abc1111", -1),
        ("no digits", "abc", -1),
        ("one digit", "a5b", -1),
        ("second one is 0", "ck077", 0),
        ("largest first", "98", 8),
        ("largest last", "89", 8),
        ("repeated digits", "5566", 5),
        ("only zeros", "00", -1),
        ("all the digits", "9876543210", 8),
    ]

    sol = Solution()
    for name, s, expected in tests:
        result = sol.secondHighest(s)
        print("OK " if result == expected else "BAD", name, "->", result, f"(expected {expected})")
