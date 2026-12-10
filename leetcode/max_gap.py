class Solution:
    def maximumGap(self, nums):
        if len(nums) < 2:
            return 0
        nums.sort()
        res = 0
        for i in range(1, len(nums)):
            res = max(res, nums[i] - nums[i - 1])
        return res

if __name__ == "__main__":
    s = Solution()
    print(s.maximumGap([3, 6, 9, 1]))
    print(s.maximumGap([10]))
