class Solution:
    def numSquares(self, n: int) -> int:
        perfect_nums = [i**2 for i in range(1, 101)]
        dp = [n + 1] * (n + 1)
        dp[0] = 0

        for val in range(1, n + 1):
            for p in perfect_nums:
                if val - p >= 0:
                    dp[val] = min(dp[val], 1 + dp[val - p])
        return dp[n]