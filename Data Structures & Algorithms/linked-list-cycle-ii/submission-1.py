# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        seen=set()
        curr=head
        while curr:
            if curr in seen:
                return curr
            seen.add(curr)
            curr=curr.next
        return None