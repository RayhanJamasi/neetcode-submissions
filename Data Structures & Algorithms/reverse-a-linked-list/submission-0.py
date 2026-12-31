# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        prev = None
        curr = head

        if curr == None:
            return None
        next_node = curr.next

        while curr:
            
            curr.next = prev
            prev = curr
            curr = next_node
            if curr == None:
                break
            next_node = next_node.next

        head = prev

        return head
