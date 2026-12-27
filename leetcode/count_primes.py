class Solution:
    def countPrimes(self, n):
        # n 小于等于 1 时，不存在小于 n 的质数
        if n <= 1:
            return 0

        # is_prime[i] 表示数字 i 是否为质数，初始全部假设为质数
        is_prime = [True] * n
        is_prime[0] = False
        is_prime[1] = False

        # 只需要筛到 sqrt(n)，更大的因数已经被标记过
        for i in range(2, int(n ** 0.5) + 1):
            if is_prime[i]:
                # 从 i*i 开始标记 i 的倍数，避免重复标记
                for j in range(i * i, n, i):
                    is_prime[j] = False

        # 统计剩余的质数数量
        return sum(is_prime)


if __name__ == "__main__":
    s = Solution()
    print(s.countPrimes(10))
    print(s.countPrimes(0))
    print(s.countPrimes(1))
