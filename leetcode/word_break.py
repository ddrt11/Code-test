class Solution:
    def wordBreak(self, s, wordDict):
        word_set = set(wordDict)
        n = len(s)
        dp = [False] * (n + 1)
        dp[0] = True
        for i in range(1, n+1):
            for j in range(i):
                if dp[j] and s[j:i] in word_set:
                    dp[i] = True
                    break
        return dp[n]

if __name__ == "__main__":
    s = Solution()
    print(s.wordBreak("leetcode", ["leet","code"]))
    print(s.wordBreak("applepenapple", ["apple","pen"]))
    print(s.wordBreak("catsandog", ["cats","dog","sand","and","cat"]))
