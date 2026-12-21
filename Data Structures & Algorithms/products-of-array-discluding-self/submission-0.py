class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        integer array nums, return array output where output[i] is product of all elements, excpet the current index nums[i]

        #Base cases:
        min length is 2..so if its 2 we can just return the other number

        [1,2]
        [2,1]

        #Brute force --> just loop through whole array, and for each index we calculate the product of all others except it. On^2. 

        #Optimal --> we can use suffix and prefix product

        pp=1
        sp=2x4x6 = 48

        pp=1
        sp = 4x6 = 24

        pp=1x2 = 2
        sp=6

        pp=1x2x4 = 8
        sp=1

        Get all ppxsp in O(n) time complexity.
        1 2 4 6
        i
        pp=[1,1,2,8] --> keep track of all pps and sps.
        sp=[48,24,6,1]

        formual --> pp[i] = pp[i-1] * nums[i-1]
                    sp[i] = sp[i+1] * nums[i+1]
        """

        if len(nums) == 2:
            return nums[::-1]

        sp = [1] * len(nums)
        pp = [1] * len(nums)

        #calculate sp first
        for i in range(len(nums)):
            if i == 0:
                continue
            pp[i] = pp[i-1] * nums[i-1]

        for i in range(len(nums)-1, -1, -1):
            if i == len(nums)-1:
                continue

            sp[i] = sp[i+1] * nums[i+1]


        output = [1] * len(nums)
        #get final output array multiplying all sps and pps
        for i in range(len(nums)):
            output[i] = sp[i] * pp[i]


        return output



