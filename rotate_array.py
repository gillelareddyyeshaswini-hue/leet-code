class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)
        k = k % n

        while k > 0:
            temp = nums[-1]

            for i in range(n-1, 0, -1):
                nums[i] = nums[i-1]

            nums[0] = temp
            k -= 1