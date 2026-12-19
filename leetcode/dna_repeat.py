class Solution:
    def findRepeatedDnaSequences(self, s):
        seen = set()
        res = set()
        # 截取长度为10的子串
        for i in range(len(s) - 9):
            sub = s[i:i+10]
            if sub in seen:
                res.add(sub)
            else:
                seen.add(sub)
        return list(res)

if __name__ == "__main__":
    sol = Solution()
    print(sol.findRepeatedDnaSequences("AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"))
    print(sol.findRepeatedDnaSequences("AAAAAAAAAAAAA"))
