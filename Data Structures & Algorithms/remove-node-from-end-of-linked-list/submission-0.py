# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # intuition: linked list
        # n=1 = current.next == null
        # n=2 = current.next.next == null
        # n=3 = current.next.next.next == null
        
        # remove = node to remove
        # previous = node before remove node
        # border = where end of the list itself

        remove = head
        previous = None
        border = head

        # border need to ahead of remove node
        for i in range(n-1):
            border = border.next

        # then move until border.next is null
        while border.next != None:
            previous = remove
            remove = remove.next
            border = border.next

        # if we are removing head
        if previous == None:
            return head.next

        # at this position, remove, previous, and forder is sorted.
        previous.next = remove.next # skip the remove itself

        return head


