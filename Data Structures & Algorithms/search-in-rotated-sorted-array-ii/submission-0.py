class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        left,right=0,len(nums)-1
        while left<=right:
            mid=(left+right)//2
            if target==nums[mid]:
                return True
            if nums[left]==nums[mid]:
                left+=1
                continue
            
            if nums[left]<nums[mid]:
                if nums[left]<=target<nums[mid]:
                    right=mid-1
                else:
                    left=mid+1
            else:
                if nums[mid]<target<=nums[right]:
                    left=mid+1
                else:
                    right=mid-1
        return False
#Time: O(log N) since it has duplicates, if no duplicates it wud be O(N)
#space:O(1)
        