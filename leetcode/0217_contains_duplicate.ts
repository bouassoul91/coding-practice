// Contains Duplicate (Easy)
// https://leetcode.com/problems/contains-duplicate/
// Idea: a Set drops duplicates, so if it is smaller than the list, a number appeared twice
// Time: O(n)   building the Set reads each number once
// Space: O(n)  the Set can hold every number
// See also: 0217_contains_duplicate.js (loop version, can stop early)

function containsDuplicate(nums: number[]): boolean {
    return new Set(nums).size !== nums.length;
}

console.log(containsDuplicate([1, 2, 3, 1])); // true
console.log(containsDuplicate([1, 2, 3, 4])); // false
console.log(containsDuplicate([5]));          // false
