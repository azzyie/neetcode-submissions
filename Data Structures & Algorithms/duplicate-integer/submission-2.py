class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        test = len(nums)
        sort = (set(nums))
        test1 = len(sort)
        return test > test1
    
