// Contains Duplicate (Easy)
// https://leetcode.com/problems/contains-duplicate/
// Idea: remember the numbers already seen, and stop at the first one that comes back
// Time: O(n)   one loop, and each seen.has() is one step
// Space: O(n)  seen can hold every number
// See also: 0217_contains_duplicate.ts (one-line version)

/**
 * @param {number[]} nums
 * @return {boolean}
 */
const containsDuplicate = function (nums) {
    const seen = new Set();

    for (const num of nums) {
        if (seen.has(num)) {
            return true;
        }

        seen.add(num);
    }

    return false;
};

console.log(containsDuplicate([1, 2, 3, 1])); // true
console.log(containsDuplicate([1, 2, 3, 4])); // false
console.log(containsDuplicate([5]));          // false
