// Valid Palindrome (Easy)
// https://leetcode.com/problems/valid-palindrome/
// Idea: two pointers, one at each end, moving towards each other and skipping unwanted characters
// Time: O(n)   each step moves at least one pointer
// Space: O(1)  only left and right, no new string
// Redo on: 2027-01-05
// See also: 0125_valid_palindrome.py (clean and reverse version)

const isAlnum = (c) => /[a-z0-9]/i.test(c);

/**
 * @param {string} s
 * @return {boolean}
 */
const isPalindrome = function (s) {
    let left = 0;
    let right = s.length - 1;

    while (left < right) {
        if (!isAlnum(s[left])) {
            left++;
        } else if (!isAlnum(s[right])) {
            right--;
        } else if (s[left].toLowerCase() !== s[right].toLowerCase()) {
            return false;
        } else {
            left++;
            right--;
        }
    }

    return true;
};

const tests = [
    ["A man, a plan, a canal: Panama", true],
    ["race a car", false],
    [" ", true],
    ["0P", false],
    ["ab_a", true],
];

for (const [text, expected] of tests) {
    const result = isPalindrome(text);
    console.log(result === expected ? "OK " : "BAD", JSON.stringify(text), result);
}
