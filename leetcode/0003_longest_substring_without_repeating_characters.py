# Longest Substring Without Repeating Characters (Medium)
# https://leetcode.com/problems/longest-substring-without-repeating-characters/
# Idea: sliding window, when a letter repeats, remove letters from the left until it is gone
# n = length of s, k = number of different characters
# Time: O(n * k)  one loop, and "in" and pop(0) read the list, at most k items
# Space: O(k)     the list never holds the same character twice
# Redo on: 2027-01-11
# Next time: use a set and a left pointer to get O(n)


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = []  # the letters in the window, in order
        max_count = 0

        for c in s:
            while c in seen:
                seen.pop(0)

            seen.append(c)
            max_count = max(max_count, len(seen))

        return max_count


if __name__ == "__main__":
    tests = [
        ("example 1", "abcabcbb", 3),
        ("example 2, all the same", "bbbbb", 1),
        ("example 3", "pwwkew", 3),
        ("empty", "", 0),
        ("one space", " ", 1),
        ("no repeats", "abcdef", 6),
        ("repeat in the middle", "abba", 2),
        ("don't restart from zero", "dvdf", 3),
        ("longest in the middle", "tmmzuxt", 5),
        ("moves the repeated letter", "ababc", 3),
        ("same letter twice in a row", "abaac", 2),
        ("very long", "abcdefghij" * 5000, 10),
    ]

    sol = Solution()
    for name, s, expected in tests:
        result = sol.lengthOfLongestSubstring(s)
        print("OK " if result == expected else "BAD", name, "->", result, f"(expected {expected})")
