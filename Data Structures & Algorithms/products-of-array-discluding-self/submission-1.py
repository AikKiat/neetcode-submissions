class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        Use prefix and suffix product to obtain the product of all other elements apart from the given index.

        How prefix product works:
        ..........................position
        (product up till position) -> (1)

        How Suffix product works:
        position.......................
                (product form subsequent elements after this position) -> (2)
        Hence, (1) * (2) = product for all elements apart from given elements (self)
        """

        #generate prefix product
        prefix_product = [1] * len(nums)
        for i in range(1,len(nums)):
            prefix_product[i] = prefix_product[i-1] * nums[i-1]

        #generate suffix product
        suffix_product = [1] * len(nums)
        for i in range(len(nums)-2, -1, -1):
            suffix_product[i] = suffix_product[i+1] * nums[i+1]

        #now generate result
        result = []

        for i in range(len(nums)):
            result.append(prefix_product[i] * suffix_product[i])

        return result
        