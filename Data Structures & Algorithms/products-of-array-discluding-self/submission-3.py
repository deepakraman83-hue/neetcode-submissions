class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix,suffix=1,1
        ans=[1]*len(nums)
        for i in range(len(nums)):
            ans[i]=prefix
            prefix*=nums[i]
        for y in range(len(nums)-1,-1,-1):
            ans[y]*=suffix
            suffix*=nums[y]
        return ans
    #time:O(N) two separate linear traverals
    #space:O(N) memory allocated wud be size of N