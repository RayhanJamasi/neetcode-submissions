# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        node1 = list1
        node2 = list2
        output = ListNode()
        output.val = None
        output_head = output

        if node1 == None:
            return node2
        elif node2 == None:
            return node1

        while node1 != None and node2 != None:

            if output.val != None:
                output.next = ListNode()
                output = output.next

            if node1.val < node2.val:
                output.val = node1.val
                node1 = node1.next
                
            else:
                output.val = node2.val
                node2 = node2.next

        while node1 != None:
            output.next = ListNode()
            output = output.next
            output.val = node1.val
            node1 = node1.next
            
        while node2 != None:
            output.next = ListNode()
            output = output.next
            output.val = node2.val
            node2 = node2.next
            
        return output_head



            

        