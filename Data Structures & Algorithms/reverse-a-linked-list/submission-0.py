# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head):
        if head is None:
            return head
        if head.next is None:
            return head
        prev = head
        cur = head.next
        prev.next = None

        while cur != None:
            print(prev.val, cur.val)
            
            next_item = cur.next
            cur.next = prev
            
            prev = cur
            cur = next_item

        return prev
        