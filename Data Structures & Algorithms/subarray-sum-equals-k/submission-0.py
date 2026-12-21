class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        cnt = 0
        n = len(nums)
        cur = 0
        prefix_map = {0: 1} # sum 為 0 有一個 (不選任何數的時候)
        for i in range(n):
            cur += nums[i]
            if cur - k in prefix_map:
                cnt += prefix_map[cur - k] # 能切出一個 sum 為 k 的 subarray
            prefix_map[cur] = prefix_map.get(cur, 0) + 1
        return cnt