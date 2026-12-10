class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        result = []

        for i in range(len(nums)):
            product = 1

            for j in range(len(nums)):
                if i != j:
                    product *= nums[j]

            result.append(product)

        return result