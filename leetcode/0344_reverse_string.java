// Reverse String (Easy)
// https://leetcode.com/problems/reverse-string/
// Idea: swap the first and last characters, then move towards the middle
// Time: O(n)   one loop over half of the array, and we ignore the 1/2
// Space: O(1)  only temp and i, the array is changed in place
// Redo on: 2027-01-08

// Main comes first so that "java 0344_reverse_string.java" can run this file directly
class Main {
    public static void main(String[] args) {
        String[] inputs   = {"hello", "Hannah", "ab", "a", "abc", ""};
        String[] expected = {"olleh", "hannaH", "ba", "a", "cba", ""};

        Solution sol = new Solution();
        for (int i = 0; i < inputs.length; i++) {
            char[] s = inputs[i].toCharArray();
            sol.reverseString(s);
            String result = new String(s);
            System.out.println((result.equals(expected[i]) ? "OK  " : "BAD ") + inputs[i] + " -> " + result);
        }
    }
}

class Solution {
    public void reverseString(char[] s) {
        for (int i = 0; i < s.length / 2; i++) {
            char temp = s[i];
            s[i] = s[s.length - 1 - i];
            s[s.length - 1 - i] = temp;
        }
    }
}
