class Solution:
    def trailingZeroes(self, n):
        ans = 0
        while n > 0:
            n = n // 5
            ans += n
        return ans

if __name__ == "__main__":
    s = Solution()
    print(s.trailingZeroes(3))
    print(s.trailingZeroes(5))
    print(s.trailingZeroes(0))
