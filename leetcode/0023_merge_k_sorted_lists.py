# Merge k Sorted Lists (Hard)
# https://leetcode.com/problems/merge-k-sorted-lists/
# Idea: merge the lists one by one, reusing mergeTwoLists from problem 21
# N = number of boxes in all the lists together, k = number of lists
# Time: O(N * k)  the merged list can be read again for each of the k lists
# Space: O(1)     it reuses the boxes that already exist
# Redo on: 2027-01-11
# Next time: merge the lists in pairs, like a tournament, to get O(N log k)


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        merged_list = ListNode()  # dummy node, not part of the answer
        tail = merged_list

        while list1 and list2:
            if list1.val < list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next

            tail = tail.next

        # One list is finished: attach all the rest of the other one in one step
        if list1:
            tail.next = list1
        else:
            tail.next = list2

        return merged_list.next

    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        merged_lists = None

        for c in lists:
            merged_lists = self.mergeTwoLists(merged_lists, c)

        return merged_lists


# Helpers for testing on my computer (LeetCode does this for us)
def build(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(node):
    result = []
    while node:
        result.append(node.val)
        node = node.next
    return result


if __name__ == "__main__":
    tests = [
        ("example 1", [[1, 4, 5], [1, 3, 4], [2, 6]], [1, 1, 2, 3, 4, 4, 5, 6]),
        ("no lists", [], []),
        ("one empty list", [[]], []),
        ("one list", [[1, 2, 3]], [1, 2, 3]),
        ("some are empty", [[], [1], [], [0, 2]], [0, 1, 2]),
        ("all the same", [[2], [2], [2]], [2, 2, 2]),
        ("negative numbers", [[-5, 0], [-3], [-10, 7]], [-10, -5, -3, 0, 7]),
        ("many lists", [[i] for i in range(1000, 0, -1)], list(range(1, 1001))),
    ]

    sol = Solution()
    for name, lists, expected in tests:
        result = to_list(sol.mergeKLists([build(v) for v in lists]))
        print("OK " if result == expected else "BAD", name, "->", result[:10], f"(expected {expected[:10]})")
