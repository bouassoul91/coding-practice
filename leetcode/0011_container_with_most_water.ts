// Container With Most Water (Medium)
// https://leetcode.com/problems/container-with-most-water/
// Idea: two pointers, start with the widest pair and always move the shorter wall
// Why it is safe: the shorter wall limits the water, so a narrower pair with it can never hold more
// Time: O(n)   one while loop, each step moves one pointer
// Space: O(1)  only three variables, no list
// Redo on: 2027-01-06

function maxArea(height: number[]): number {
    let left = 0;
    let right = height.length - 1;
    let maxVol = 0;

    while (left < right) {
        maxVol = Math.max(maxVol, (right - left) * Math.min(height[left], height[right]));

        if (height[left] < height[right]) {
            left++;
        } else {
            right--;
        }
    }

    return maxVol;
}

const tests: [string, number[], number][] = [
    // LeetCode examples
    ["example 1", [1, 8, 6, 2, 5, 4, 8, 3, 7], 49],
    ["example 2", [1, 1], 1],

    // normal cases
    ["two ends are best", [4, 3, 2, 1, 4], 16],
    ["tallest wall not used", [1, 2, 4, 3], 4],
    ["going up", [1, 2, 3, 4, 5], 6],
    ["going down", [5, 4, 3, 2, 1], 6],

    // special cases
    ["two walls, one is 0", [0, 2], 0],
    ["all zeros", [0, 0, 0], 0],
    ["zeros in between", [0, 5, 0, 5, 0], 10],
    ["all the same height", [5, 5, 5, 5], 15],
    ["tall walls side by side", [2, 3, 4, 5, 18, 17, 6], 17],
    ["tall walls in the middle", [1, 100, 100, 1], 100],

    // speed: 100,000 walls
    ["very long list", new Array(100000).fill(10000), 999990000],
];

for (const [name, height, expected] of tests) {
    const start = Date.now();
    const result = maxArea(height);
    const ms = Date.now() - start;
    console.log(result === expected ? "OK " : "BAD", name, "->", result, `(expected ${expected}, ${ms} ms)`);
}
