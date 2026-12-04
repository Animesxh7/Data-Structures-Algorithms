class Solution:
    def minCost(self, nums: list[int]) -> int:
        ans = float('inf')
        i = 0
        while i <len(nums):
            j = i
            while j<len(nums) and nums[j] == nums[i]:
                j+=1
            left = i
            right = j-1
            if left<=len(nums)-2 and right>=1:
                cost = nums[i]*(len(nums)-right-1+left)
                ans = min(ans,cost)
            i = j
        return ans
        