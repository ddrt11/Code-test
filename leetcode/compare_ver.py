class Solution:
    def compareVersion(self, version1, version2):
        v1 = list(map(int, version1.split('.')))
        v2 = list(map(int, version2.split('.')))
        m, n = len(v1), len(v2)
        for i in range(max(m, n)):
            a = v1[i] if i < m else 0
            b = v2[i] if i < n else 0
            if a < b:
                return -1
            elif a > b:
                return 1
        return 0

if __name__ == "__main__":
    s = Solution()
    print(s.compareVersion("1.2", "1.10"))
    print(s.compareVersion("1.01", "1.001"))
    print(s.compareVersion("1.0", "1.0.0.0"))
