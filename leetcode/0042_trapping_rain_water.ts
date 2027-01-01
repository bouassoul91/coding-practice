// Trapping Rain Water (Hard)
// https://leetcode.com/problems/trapping-rain-water/
// Idea: the water above a position = the shorter of the tallest walls on each side - its own height
//       Two pointers: always work on the side with the lower wall
// Why it is safe: the other side already has a wall tall enough to hold the water
// Time: O(n)   one while loop, each step moves one pointer
// Space: O(1)  always five variables, no list
// Redo on: 2027-01-07

function trap(height: number[]): number {
    let left = 0;
    let right = height.length - 1;

    let leftMax = 0; // tallest wall seen from the left
    let rightMax = 0; // tallest wall seen from the right
    let water = 0;

    while (left < right) {
        if (height[left] < height[right]) {
            if (height[left] >= leftMax) {
                leftMax = height[left];
            } else {
                water += leftMax - height[left];
            }

            left++;
        } else {
            if (height[right] >= rightMax) {
                rightMax = height[right];
            } else {
                water += rightMax - height[right];
            }

            right--;
        }
    }

    return water;
}

const tests: [string, number[], number][] = [
    // LeetCode examples
    ["example 1", [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6],
    ["example 2", [4, 2, 0, 3, 2, 5], 9],

    // normal cases
    ["bump inside a hole", [3, 0, 1, 0, 2], 5],
    ["simple hole", [3, 0, 3], 3],
    ["tall wall in the middle", [1, 0, 5, 0, 1], 2],
    ["small bumps inside", [5, 1, 2, 1, 5], 11],

    // special cases: nothing is trapped
    ["one wall", [5], 0],
    ["two walls", [5, 5], 0],
    ["going up", [1, 2, 3], 0],
    ["going down", [3, 2, 1], 0],
    ["flat", [2, 2, 2], 0],
    ["all zeros", [0, 0, 0], 0],

    // speed: 100,000 positions
    ["very long hole", [10000, ...new Array(99998).fill(0), 10000], 999980000],
];

for (const [name, height, expected] of tests) {
    const start = Date.now();
    const result = trap(height);
    const ms = Date.now() - start;
    console.log(result === expected ? "OK " : "BAD", name, "->", result, `(expected ${expected}, ${ms} ms)`);
}
