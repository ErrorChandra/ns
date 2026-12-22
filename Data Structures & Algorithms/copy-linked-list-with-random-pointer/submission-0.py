"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # storing maping between old and new
        nodeMap = {}
        
        if head == None:
            return None

        newHead = None
        dummy = head
        
        # make a copy 1:1 and map it
        while dummy != None:
            newNode = Node(dummy.val, None, None)                
        
            # put to map
            nodeMap[dummy] = newNode

            # move forward
            dummy = dummy.next

        # assign the next and random
        dummy = head
        while dummy != None:
            newNode = nodeMap[dummy]
            nextOnNewNode = nodeMap[dummy.next] if dummy.next is not None else None 
            randomOneNewNode = nodeMap[dummy.random] if dummy.random is not None else None

            # assign it
            newNode.next = nextOnNewNode
            newNode.random = randomOneNewNode

            # move forward
            dummy = dummy.next

        return nodeMap[head]