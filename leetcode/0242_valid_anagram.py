# Valid Anagram (Easy)
# https://leetcode.com/problems/valid-anagram/
# Idea: same length, and every letter appears the same number of times in both strings
# With lowercase English letters (at most 26 different ones):
# Time: O(n)   at most 26 rounds, and each .count() reads the string once
# Space: O(n) for version 1, because s + t creates a new string
#        O(1) for version 2, because the set holds at most 26 letters
# Redo on: 2027-01-04


class Solution:
    # Version 1: save the difference for each letter, then check they are all 0
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        counts = {}
        for letter in set(s + t):
            counts[letter] = s.count(letter) - t.count(letter)

        return all(value == 0 for value in counts.values())

    # Version 2: no dictionary, stop at the first letter that doesn't match
    def isAnagramEarlyStop(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        for letter in set(s):
            if s.count(letter) != t.count(letter):
                return False

        return True


if __name__ == "__main__":
    sol = Solution()

    for is_anagram in (sol.isAnagram, sol.isAnagramEarlyStop):
        print(is_anagram.__name__)
        print(is_anagram("anagram", "nagaram"))  # True
        print(is_anagram("rat", "car"))          # False
        print(is_anagram("aacc", "ccac"))        # False
        print(is_anagram("a", "ab"))             # False
