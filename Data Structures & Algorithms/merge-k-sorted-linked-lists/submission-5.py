# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        res = curr = ListNode(-1)
        j = 0

        while lists and j != 10:
            while lists and lists[0] == None:
                del lists[0]
            if not lists:
                break
            
            lowest, index = lists[0], 0
            for i, l in enumerate(lists):
                if l.val < lowest.val:
                    lowest = l
                    index = i
            
            curr.next = lowest
            curr = curr.next
            lists[index] = curr.next

            if lists[index] == None:
                del lists[index]

            j += 1
        return res.next