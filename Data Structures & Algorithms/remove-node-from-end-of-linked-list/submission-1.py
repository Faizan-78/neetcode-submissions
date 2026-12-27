# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0)
        dummy.next = head
        slow = dummy
        fast = dummy 
        for i in range(n):
            fast = fast.next
        while fast.next:
            slow = slow.next
            fast = fast.next 
        slow.next = slow.next.next
        return dummy.next




        # curr = head
        # nums = []
        # while curr:
        #     nums.append(curr.val)
        #     curr = curr.next
        # l = len(nums)
        # k = l - n
        # del nums[k]

        # dummy = ListNode(0)
        # tail = dummy
        # for num in nums:
        #     tail.next = ListNode(num)
        #     tail = tail.next
        # return dummy.next
