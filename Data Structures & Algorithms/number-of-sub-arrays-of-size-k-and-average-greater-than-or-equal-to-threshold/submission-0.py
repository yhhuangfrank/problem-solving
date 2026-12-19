class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        cnt = 0
        n = len(arr)
        l = 0
        cur = 0
        for r in range(l, n):
            if r - l + 1 > k:
                cur -= arr[l]
                l += 1
            cur += arr[r]
            if r - l + 1 == k and cur >= k * threshold:
                cnt += 1
        return cnt