class Solution:
    def rotate(self, nums, k):
        n = len(nums)
        k %= n
        def reverse(l, r):
            while l < r:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1
                r -= 1
        reverse(0, n - 1)
        reverse(0, k - 1)
        reverse(k, n - 1)

if __name__ == "__main__":
    sol = Solution()
    arr = [1,2,3,4,5,6,7]
    sol.rotate(arr, 3)
    print(arr)
