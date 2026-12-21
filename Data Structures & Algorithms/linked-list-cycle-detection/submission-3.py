# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # second attempt after reading the solution.
        # same concept with first solution, but the while loop should be improved

        if head == None:
            return False

        slow = head
        fast = head

        # check loop using fast node
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True
        
        return False
