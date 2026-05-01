class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        store = []
        seen = set(nums)

        for i in range(1, len(nums)+1):
            if i not in seen:
                store.append(i)

        return store
