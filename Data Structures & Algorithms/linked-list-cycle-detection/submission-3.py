# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        if head == None: return False

        slow = head
        fast = head.next

        while fast:

            slow = slow.next
            fast = fast.next

            if fast == slow:
                return True

            if fast == None:
                return False

            fast = fast.next

            if fast == slow:
                return True

        return False
        
        # nodes_visited = set()
        # curr = head

        # while curr:
        #     if curr in nodes_visited:
        #         return True

        #     nodes_visited.add(curr)
        #     curr = curr.next

        # return False