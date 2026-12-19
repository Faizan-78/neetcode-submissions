class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        ans = 0
        length = 1
        for num in seen:
            if num - 1 not in seen:
                length = 1
                while num + 1 in seen:
                   length += 1
                   num += 1
                ans = max(ans,length)
        return ans


        '''count = 1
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
        return ans'''