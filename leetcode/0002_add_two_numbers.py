# Add Two Numbers (Medium)
# https://leetcode.com/problems/add-two-numbers/
# Idea: add digit by digit like on paper, and keep the carry for the next round.
#       A dummy node starts the answer, so every digit is attached the same way.
# m, n = lengths of the two lists
# Time: O(max(m, n))   one loop over the longer list
# Space: O(max(m, n))  the answer list grows with the input
# Redo on: 2027-01-04


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        startList = ListNode()  # dummy node, not part of the answer
        tailList = startList
        carry = 0

        while l1 or l2:
            total = carry

            if l1:
                total += l1.val
                l1 = l1.next

            if l2:
                total += l2.val
                l2 = l2.next

            tailList.next = ListNode(total % 10)
            tailList = tailList.next
            carry = total // 10

        if carry:
            tailList.next = ListNode(carry)

        return startList.next


# Helpers for testing on my computer (LeetCode does this for us)
def build(values):
    """[2, 4, 3]  ->  2 -> 4 -> 3 -> None"""
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(node):
    """2 -> 4 -> 3 -> None  ->  [2, 4, 3]"""
    result = []
    while node:
        result.append(node.val)
        node = node.next
    return result


if __name__ == "__main__":
    sol = Solution()

    print(to_list(sol.addTwoNumbers(build([2, 4, 3]), build([5, 6, 4]))))  # [7, 0, 8]
    print(to_list(sol.addTwoNumbers(build([0]), build([0]))))              # [0]
    print(to_list(sol.addTwoNumbers(build([9, 9]), build([1]))))           # [0, 0, 1]
    print(to_list(sol.addTwoNumbers(build([5]), build([5]))))              # [0, 1]
