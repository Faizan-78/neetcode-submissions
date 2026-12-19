class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        count = 1
        ans = 1
        nums.sort()
        if not nums:
            return 0
    
        for i in range(1,len(nums)):
            
                if nums[i] == nums[i-1]:
                    continue

                elif nums[i] == nums[i-1] + 1:
                    count += 1
                

                else:
                    count = 1
                ans = max(ans,count)
        return ans