# Merge Two Sorted Lists (Easy)
# https://leetcode.com/problems/merge-two-sorted-lists/
# Idea: compare the first box of each list, attach the smaller one, and move that list forward
# n = number of boxes in both lists together
# Time: O(n)   one loop, each round takes one box
# Space: O(1) for version 1, because it reuses the boxes that already exist
#        O(n) for version 2, because it creates a new box for each value
# Redo on: 2027-01-09


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    # Version 1: reuse the existing boxes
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

    # Version 2: create a new box for each value
    def add_node(self, tail, value):
        new_node = ListNode(value)
        tail.next = new_node
        return new_node

    def mergeTwoListsNewNodes(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        merged_list = ListNode()
        tail = merged_list

        while list1 or list2:
            if list1 and list2:
                if list1.val < list2.val:
                    tail = self.add_node(tail, list1.val)
                    list1 = list1.next
                else:
                    tail = self.add_node(tail, list2.val)
                    list2 = list2.next
            elif list1:
                tail = self.add_node(tail, list1.val)
                list1 = list1.next
            else:
                tail = self.add_node(tail, list2.val)
                list2 = list2.next

        return merged_list.next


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
        ("example 1", [1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4]),
        ("both empty", [], [], []),
        ("first one empty", [], [0], [0]),
        ("second one empty", [1, 2], [], [1, 2]),
        ("different lengths", [5], [1, 2, 4], [1, 2, 4, 5]),
        ("no mixing", [1, 2], [3, 4], [1, 2, 3, 4]),
        ("same numbers", [2, 2], [2], [2, 2, 2]),
        ("negative numbers", [-3, 0], [-5, 2], [-5, -3, 0, 2]),
    ]

    sol = Solution()
    for merge in (sol.mergeTwoLists, sol.mergeTwoListsNewNodes):
        print(merge.__name__)
        for name, a, b, expected in tests:
            result = to_list(merge(build(a), build(b)))
            print("OK " if result == expected else "BAD", name, "->", result, f"(expected {expected})")
