# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # intuition: move it to array, then print another array so O(n) space
        # but it will not utilize the linked list.
        # to use linked list, it will cause loop from head-tail-head-tail...
        # from the hint, create two pointer: slow and fast, this way we can find the mid point.
        # then reverse the second half of the list
        # then stich them back

        if head == None:
            return None

        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        # slow will be on the second half of the head now.
        list2 = slow.next # becareful, we want to grab the next,
        slow.next = None # terminate it 

        # reverse that
        node = list2
        previous = None
    
        while node != None:
            temp = node.next
            node.next = previous
            previous = node
            node = temp

        # keep track head
        list1 = head
        list2 = previous

        while list1 != None and list2 != None:
            # store next nodes on both
            temp1 = list1.next
            temp2 = list2.next

            # route it
            list1.next = list2
            list2.next = temp1

            list1 = temp1
            list2 = temp2

        return None

            







