
class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        
        ans = 0

        # Count normal pyramids
        dp = [row[:] for row in grid]

        for i in range(m - 2, -1, -1):
            for j in range(1, n - 1):
                if dp[i][j] == 1:
                    dp[i][j] = min(
                        dp[i + 1][j - 1],
                        dp[i + 1][j],
                        dp[i + 1][j + 1]
                    ) + 1

                    ans += dp[i][j] - 1

        # Count inverse pyramids
        dp = [row[:] for row in grid]

        for i in range(1, m):
            for j in range(1, n - 1):
                if dp[i][j] == 1:
                    dp[i][j] = min(
                        dp[i - 1][j - 1],
                        dp[i - 1][j],
                        dp[i - 1][j + 1]
                    ) + 1

                    ans += dp[i][j] - 1

        return ans

        