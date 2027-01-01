// Valid Parentheses (Easy)
// https://leetcode.com/problems/valid-parentheses/
// Idea: use a stack, the last bracket opened must be the first one closed
// Time: O(n)   each bracket is pushed and popped at most once
// Space: O(n)  worst case: the stack holds every bracket, like "(((("
// Redo on: 2027-01-05
// See also: 0020_valid_parentheses.java (stops at the first wrong bracket)

/**
 * @param {string} s
 * @return {boolean}
 */
const isValid = function (s) {
    const stack = [];
    const parentheses = { "(": ")", "{": "}", "[": "]" };

    for (const c of s) {
        if (parentheses[stack[stack.length - 1]] === c) {
            stack.pop();
        } else {
            stack.push(c);
        }
    }

    return stack.length === 0;
};

const tests = [
    ["()[]{}", true],
    ["([])", true],
    ["(]", false],
    ["([)]", false],
    ["(", false],
    ["]", false],
    ["](", false],
];

for (const [text, expected] of tests) {
    const result = isValid(text);
    console.log(result === expected ? "OK " : "BAD", JSON.stringify(text), result);
}
