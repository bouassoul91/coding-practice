// Valid Parentheses (Easy)
// https://leetcode.com/problems/valid-parentheses/
// Idea: use a stack, the last bracket opened must be the first one closed
// Time: O(n)   each bracket is pushed and popped at most once
// Space: O(n)  worst case: the stack holds every bracket, like "(((("
// Redo on: 2027-01-05
// See also: 0020_valid_parentheses.js (shorter version)

import java.util.*;

// Main comes first so that "java 0020_valid_parentheses.java" can run this file directly
class Main {
    public static void main(String[] args) {
        String[] texts = {"()[]{}", "([])", "(]", "([)]", "(", "]", "]("};
        boolean[] expected = {true, true, false, false, false, false, false};

        Solution sol = new Solution();
        for (int i = 0; i < texts.length; i++) {
            boolean result = sol.isValid(texts[i]);
            System.out.println((result == expected[i] ? "OK  " : "BAD ") + texts[i] + " " + result);
        }
    }
}

class Solution {
    public boolean isValid(String s) {
        if (s.length() % 2 != 0) return false;

        Deque<Character> stack = new ArrayDeque<>();
        Map<Character, Character> codes = Map.of('(', ')', '{', '}', '[', ']');

        for (char c : s.toCharArray()) {
            if (!stack.isEmpty() && codes.get(stack.peek()) == c) {
                stack.pop();
            } else if (codes.containsKey(c)) {
                stack.push(c);
            } else {
                return false;
            }
        }

        return stack.isEmpty();
    }
}
