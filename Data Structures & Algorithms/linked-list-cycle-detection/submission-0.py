# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        
        nodes_visited = set()
        curr = head

        while curr:
            prev_len = len(nodes_visited)
            nodes_visited.add(curr)
            new_len = len(nodes_visited)

            if prev_len == new_len:
                return True

            curr = curr.next

        return False