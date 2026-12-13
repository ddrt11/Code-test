class Solution:
    def calculateMinimumHP(self, dungeon):
        m = len(dungeon)
        n = len(dungeon[0])
        # dp[i][j] 表示从 (i,j) 走到终点需要的最少血量
        dp = [[0] * n for _ in range(m)]

        # 右下角终点
        dp[-1][-1] = max(1, 1 - dungeon[-1][-1])

        # 最后一行
        for j in range(n - 2, -1, -1):
            dp[-1][j] = max(1, dp[-1][j + 1] - dungeon[-1][j])

        # 最后一列
        for i in range(m - 2, -1, -1):
            dp[i][-1] = max(1, dp[i + 1][-1] - dungeon[i][-1])

        # 从下往上、从右往左倒推
        for i in range(m - 2, -1, -1):
            for j in range(n - 2, -1, -1):
                best = min(dp[i + 1][j], dp[i][j + 1])
                dp[i][j] = max(1, best - dungeon[i][j])
        return dp[0][0]

if __name__ == "__main__":
    s = Solution()
    print(s.calculateMinimumHP([[-2,-3,3],[-5,-10,1],[10,30,-5]]))
    print(s.calculateMinimumHP([[0]]))
