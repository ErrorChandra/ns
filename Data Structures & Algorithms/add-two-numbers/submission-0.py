# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # intuition: adding two linked list convert to integer will not work since it is 100 length.
        # I want to pick the longest one as the result, but it might be easier to just using loop
        # addition means we need to carry to the next node if any.
        # is it easier to just use O(n) space by creating new linked list?

        if l1 == None and l2 == None:
            return None
        if l1 == None and l2 != None:
            return l2
        if l1 != None and l2 == None:
            return l1

        l1Length = 1
        l2Length = 1
        l1Current = l1
        l2Current = l2
        while l1Current != None:
            l1Length += 1
            l1Current = l1Current.next
        while l2Current != None:
            l2Length += 1
            l2Current = l2Current.next

        resultHead = None
        if l1Length >= l2Length:
            resultHead = l1
        else:
            resultHead = l2

        current = resultHead
        previous = None
        carry = 0
        while current != None:       
            l1Val = 0
            if l1 == None:
                l1Val = 0
            else:
                l1Val = l1.val
            
            l2Val = 0
            if l2 == None:
                l2Val = 0
            else:
                l2Val = l2.val
            
            if carry == 0:
                sums = l1Val + l2Val
            if carry == 1:
                sums = l1Val + l2Val + carry
                carry = 0
            
            if sums < 10:
                current.val = sums
            else:
                # need to carry
                current.val = sums - 10
                carry = 1
            
            # move
            l1 = l1.next if l1 != None else None
            l2 = l2.next if l2 != None else None
            previous = current
            current = current.next

        # one of the list should end but the other might not
        if carry == 1:
            previous.next = ListNode(1)

        return resultHead