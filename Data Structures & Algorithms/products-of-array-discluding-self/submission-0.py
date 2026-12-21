class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        # PreProduct
        preProduct = [1] * n
        base = 1
        for i in range(n):
            base *= nums[i]
            preProduct[i] = base
        # PostProduct
        postProduct = [1] * n
        base = 1
        for i in range(n - 1, -1, -1):
            base *= nums[i]
            postProduct[i] = base
        res = [1] * n
        for i in range(n):
            left = preProduct[i - 1] if i - 1 >= 0 else 1
            right = postProduct[i + 1] if i + 1 < n else 1
            res[i] = left * right
        return res