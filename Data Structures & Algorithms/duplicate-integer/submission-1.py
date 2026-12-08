class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen=set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False
# Time Complexity: O(N) — checks each element at most once.
# Space Complexity: O(N) — stores up to N elements in the seen set.
