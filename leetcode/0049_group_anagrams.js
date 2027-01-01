// Group Anagrams (Medium)
// https://leetcode.com/problems/group-anagrams/
// Idea: sort the letters of each word, anagrams then get the same key ("eat", "tea" -> "aet")
// n = number of words, k = length of the longest word
// Time: O(n * k log k)  for each of the n words, sorting k letters costs k log k
// Space: O(n * k)       the map stores a key of up to k letters for up to n words
// Redo on: 2027-01-06

/**
 * @param {string[]} strs
 * @return {string[][]}
 */
const groupAnagrams = function (strs) {
    const groups = new Map(); // sorted letters -> words

    for (const str of strs) {
        const key = str.split("").sort().join("");

        if (groups.has(key)) {
            groups.get(key).push(str);
        } else {
            groups.set(key, [str]);
        }
    }

    return Array.from(groups.values());
};

// First version: compare each word with the first word of every group.
// Correct, but O(n^2) comparisons: Time Limit Exceeded on LeetCode.
const groupAnagramsSlow = function (strs) {
    const groups = new Map(); // first word of the group -> words

    const isAnagram = function (s, t) {
        if (s.length !== t.length) return false;

        for (const letter of new Set(s)) {
            if (s.split(letter).length !== t.split(letter).length) {
                return false;
            }
        }

        return true;
    };

    const findGroup = function (word, firstWords) {
        for (const first of firstWords) {
            if (isAnagram(word, first)) return first;
        }

        return null;
    };

    for (const str of strs) {
        const first = findGroup(str, groups.keys());

        if (first !== null) {
            groups.get(first).push(str);
        } else {
            groups.set(str, [str]);
        }
    }

    return Array.from(groups.values());
};

// Puts the words and the groups in a fixed order, so the order doesn't matter
const normalize = (groups) =>
    JSON.stringify(groups.map((group) => JSON.stringify([...group].sort())).sort());

const tests = [
    // LeetCode examples
    [["eat", "tea", "tan", "ate", "nat", "bat"], [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]],
    [[""], [[""]]],
    [["a"], [["a"]]],

    // extra tests
    [["", ""], [["", ""]]],                           // empty string twice
    [["abc", "def"], [["abc"], ["def"]]],             // no anagrams at all
    [["abc", "bca", "cab"], [["abc", "bca", "cab"]]], // all in one group
    [["a", "a"], [["a", "a"]]],                       // same word twice, keep both
    [["", "b", ""], [["", ""], ["b"]]],               // several empty strings
    [["aab", "abb"], [["aab"], ["abb"]]],             // same letters, different counts
    [["ab", "a", "ba"], [["ab", "ba"], ["a"]]],       // different lengths
    [["ad", "bc"], [["ad"], ["bc"]]],                 // nothing in common
];

for (const solve of [groupAnagrams, groupAnagramsSlow]) {
    console.log(solve.name);

    for (const [words, expected] of tests) {
        const result = solve([...words]);
        const ok = normalize(result) === normalize(expected);
        console.log(ok ? "OK " : "BAD", JSON.stringify(words), "->", JSON.stringify(result));
    }
}
