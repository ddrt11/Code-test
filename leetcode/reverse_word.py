class Solution:
    def reverseWords(self, s):
        parts = s.split()
        parts.reverse()
        return ' '.join(parts)

if __name__ == "__main__":
    sol = Solution()
    print(sol.reverseWords("the sky is blue"))
    print(sol.reverseWords("  hello world  "))
    print(sol.reverseWords("a good   example"))
