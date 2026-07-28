class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        cnt = 0
        seen = {}
        for num in nums:
            cnt += seen.get(num,0)
            seen[num] = seen.get(num,0)+1
        return cnt 
        