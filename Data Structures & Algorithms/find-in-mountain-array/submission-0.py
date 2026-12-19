class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        l, r = 0, mountainArr.length() - 1
        peak = 0
        while l <= r:
            m = l + (r - l) // 2
            cur = mountainArr.get(m)
            left, right = mountainArr.get(m - 1), mountainArr.get(m + 1)
            if left < cur and cur > right:
                peak = m
                break
            elif left < cur < right:
                l = m + 1
            else:
                r = m - 1
        
        # find in left part (increasing array)
        min_idx = float("inf")
        l, r = 0, peak
        while l <= r:
            m = l + (r - l) // 2
            cur = mountainArr.get(m)
            if cur == target:
                min_idx = min(min_idx, m)
                r = m - 1
            elif cur > target:
                r = m - 1
            else:
                l = m + 1
        # find in right part (decreasin array)
        l, r = peak + 1, mountainArr.length() - 1
        while l <= r:
            m = l + (r - l) // 2
            cur = mountainArr.get(m)
            if cur == target:
                min_idx = min(min_idx, m)
                r = m - 1
            elif cur > target:
                l = m + 1
            else:
                r = m - 1
        return -1 if min_idx == float("inf") else min_idx