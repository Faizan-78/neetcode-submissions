class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        ans = float('inf')
    
        while left <=right:
            mid = (left+right) // 2
            total = 0

            for pile in piles:
                hours = (pile + mid - 1) // mid
                total += hours
            if total<=h:
                ans = min(mid,ans)
                right = mid -1
            elif total > h:
                left = mid + 1
           
        return int(ans)