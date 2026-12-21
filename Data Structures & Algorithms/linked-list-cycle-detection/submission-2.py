# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # intuition: this is require two pointer, slow and fast.
        # slow move one at a time, fast move two at a time
        # if slow == fast, it means there is a cycle
        if head == None:
            return False
        
        slow = head
        fast = head.next

        while fast != None:
            if fast == slow:
                # cycle detected
                return True
            
            # slow can always reach out to next node 
            slow = slow.next

            # fast needs to move two step ahead
            if fast.next != None:
                fast = fast.next
                if fast.next != None:
                    fast = fast.next
                else:
                    # arrive at the end
                    return False
            else:
                # arrive at the end
                return False

        return False