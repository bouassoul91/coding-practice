# Coding Practice

My solutions to coding problems in different languages, mainly **Python** and **TypeScript**. Each one comes with tests, the main idea, and its time and space cost.

| Easy | Medium | Hard | Total |
|:----:|:------:|:----:|:-----:|
| 11 | 5 | 3 | **19** |

**Patterns so far:** hash maps, sets, two pointers, sliding window, stacks, linked lists, binary search

Some files keep a slow and a fast version, to show what changed and why.

## LeetCode

| # | Problem | Level | Topic | Time | Space | Solution |
|---|---------|-------|-------|------|-------|----------|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | Hash map | O(n) | O(n) | [Python](leetcode/0001_two_sum.py) |
| 2 | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | Medium | Linked list | O(max(m, n)) | O(max(m, n)) | [Python](leetcode/0002_add_two_numbers.py) |
| 3 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium | Sliding window | O(n * k) | O(k) | [Python](leetcode/0003_longest_substring_without_repeating_characters.py) |
| 4 | [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | Hard | Two pointers | O(m + n) | O(m + n) | [Python](leetcode/0004_median_of_two_sorted_arrays.py) |
| 9 | [Palindrome Number](https://leetcode.com/problems/palindrome-number/) | Easy | Math | O(n) | O(n) | [Python](leetcode/0009_palindrome_number.py) |
| 11 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium | Two pointers | O(n) | O(1) | [TypeScript](leetcode/0011_container_with_most_water.ts) |
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy | Stack | O(n) | O(n) | [JavaScript](leetcode/0020_valid_parentheses.js), [Java](leetcode/0020_valid_parentheses.java) |
| 21 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Easy | Linked list | O(n) | O(1), or O(n) for version 2 | [Python](leetcode/0021_merge_two_sorted_lists.py) |
| 23 | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard | Linked list | O(N * k) | O(1) | [Python](leetcode/0023_merge_k_sorted_lists.py) |
| 42 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Hard | Two pointers | O(n) | O(1) | [TypeScript](leetcode/0042_trapping_rain_water.ts) |
| 49 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | Hash map | O(n * k log k) | O(n * k) | [JavaScript](leetcode/0049_group_anagrams.js) |
| 53 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Medium | One pass | O(n) | O(1) | [Python](leetcode/0053_maximum_subarray.py) |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | One pass | O(n) | O(1) | [Python](leetcode/0121_best_time_to_buy_and_sell_stock.py) |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | Two pointers | O(n) | Python O(n), JavaScript O(1) | [Python](leetcode/0125_valid_palindrome.py), [JavaScript](leetcode/0125_valid_palindrome.js) |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Set | O(n) | O(n) | [TypeScript](leetcode/0217_contains_duplicate.ts), [JavaScript](leetcode/0217_contains_duplicate.js) |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | Counting | O(n) | O(n), or O(1) for version 2 | [Python](leetcode/0242_valid_anagram.py) |
| 344 | [Reverse String](https://leetcode.com/problems/reverse-string/) | Easy | Two pointers | O(n) | O(1) | [Java](leetcode/0344_reverse_string.java) |
| 704 | [Binary Search](https://leetcode.com/problems/binary-search/) | Easy | Binary search | O(log n) | O(1) | [Python](leetcode/0704_binary_search.py) |
| 1796 | [Second Largest Digit in a String](https://leetcode.com/problems/second-largest-digit-in-a-string/) | Easy | Set | O(n) | O(1) | [Python](leetcode/1796_second_largest_digit_in_a_string.py) |

## Run a solution

```bash
python leetcode/0001_two_sum.py
java leetcode/0020_valid_parentheses.java
node leetcode/0217_contains_duplicate.js
npx tsx leetcode/0217_contains_duplicate.ts
```
