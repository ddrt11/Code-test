class Solution:
    def maxProduct(self, nums):
        res = nums[0]
        cur_max = nums[0]
        cur_min = nums[0]
        for x in nums[1:]:
            # 负数会让最大最小反转，先保存
            temp_max = cur_max
            cur_max = max(x, temp_max * x, cur_min * x)
            cur_min = min(x, temp_max * x, cur_min * x)
            res = max(res, cur_max)
        return res

if __name__ == "__main__":
    sol = Solution()
    print(sol.maxProduct([2,3,-2,4]))
    print(sol.maxProduct([-2,0,-1]))
