class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        n = mountainArr.length()
        l, r = 0, n - 1
        peak = 0
        while l < r:
            m = l + (r - l) // 2
            cur = mountainArr.get(m)
            right = mountainArr.get(m + 1)
            if cur > right:
                r = m
            else:
                l = m + 1
        peak = r
        # find in left part (increasing array)
        l, r = 0, peak
        while l <= r:
            m = l + (r - l) // 2
            cur = mountainArr.get(m)
            if cur == target:
                return m
            elif cur > target:
                r = m - 1
            else:
                l = m + 1
        # find in right part (decreasin array)
        l, r = peak + 1, n - 1
        while l <= r:
            m = l + (r - l) // 2
            cur = mountainArr.get(m)
            if cur == target:
                return m
            elif cur > target:
                l = m + 1
            else:
                r = m - 1
        return -1