class Solution:
    def majorityElement(self, nums):
        cnt = 0
        res = 0
        for x in nums:
            if cnt == 0:
                res = x
            cnt += 1 if x == res else -1
        return res

if __name__ == "__main__":
    s = Solution()
    print(s.majorityElement([3,2,3]))
    print(s.majorityElement([2,2,1,1,1,2,2]))
