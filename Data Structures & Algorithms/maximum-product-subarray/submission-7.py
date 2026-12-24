class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        """
        Given an integer array nums, we must find a subarray that has the largest product. And a subarray is a Contiguous non-empty sequence of elements, within the array.

        Ideas:
        - Brute force --> we can find all possible subarrays and get the one of the highest product. However, time complexity of exponential and not compute efficient for the given 20000 length of nums array

        - Hence, can try getting the solution for a smaller subproblem, and then expanding upon it?

        2 4 -3 5
        2 8  8 8
        ^ ^
        **maintain a pointer denoting the last actively involved index, so we can determine whether or not we able to expand upon the subarray from our previos subproblem, into this enlarged problem. This is only possible if the current index we are at - the index noted by this pointer, differs by 1. Ie both indices are right next to one another and the next index we are considering as part of our subproblem expansion, is the subsequent number from the latest one that we have chosen to include.

        --> Can use Bottom Up Dp for this.
        """


        # #OLD SOLUTION (Using Bottom Fucking Up DP and then trying to maintain a fucking pointer, but who the fuck can intuitively see this fuck shit that our fucking latest bottom up dp method should contain the maximum product of only the fucking contiguous subarray that ends AT THAT FUCKING INDEX??????)

        # #Edge case: nums.length = 1 so just return the nums[0] itself
        # if len(nums) == 1: return nums[0]

        # pointer = 0
        # bottom_up_dp_array = [-float('inf')] * len(nums) 
        # bottom_up_dp_array[0] = nums[0]

        # num_negatives = 0
        # for num in nums:
        #     if num < 0:
        #         num_negatives += 1

        # if bottom_up_dp_array[0] < 0:
        #     num_negatives -= 1

        # #basically, the final result at the end of this bottom_up_dp_array represents the largest subarray product we can obtain.

        # for i in range(1,len(nums)):
        #     current = bottom_up_dp_array[i-1]
        #     if i - pointer <= 1:

        #         #then we can expand upon the subarray we have found for the smaller subproblem, as this subarray ends right at the last number of the smaller subproblem subsequent to which we have the new number coming.

        #         if nums[i] * current < 0:

        #             if nums[i] < 0:
        #                 num_negatives -= 1
     
        #             if num_negatives > 0:
        #                 bottom_up_dp_array[i] = current * nums[i]
        #                 pointer = i
        #             else:
        #                 bottom_up_dp_array[i] = max(current, nums[i])
                    
        #         else:
        #             if current * nums[i] < current or current * nums[i] < nums[i]:
        #                 bottom_up_dp_array[i] = max(current, nums[i])
        #             else:
        #                 bottom_up_dp_array[i] = current * nums[i]
        #                 pointer = i

        #             if nums[i] < 0:
        #                 num_negatives -= 1

        #     else:
        #         #we cannot expand upon the prev maximum subarray candidate. Can only use its procured result, or reject it and start a new subarray from position of this newly introduced index for larger subproblem --> nums[i]
        #         bottom_up_dp_array[i] = max(current, nums[i])

        # print(bottom_up_dp_array)

        # return bottom_up_dp_array[-1]




        """
        Intuition: 
        Becuase we have negative numbers, we need to maintain two fucking bottom up dps
        --> one for the fucking minimum, the other for the fucking maximum
        --> So, how we choose to extend the fucking minimum or maximum we will eventually keep track of the maximum when the negative fucking numbers resolve themselves.
        """

        #Edge case:
        if len(nums) == 1:
            return nums[0]

        bottom_up_min_dp = [0] * len(nums)
        bottom_up_max_dp = [0] * len(nums)

        bottom_up_min_dp[0] = nums[0]
        bottom_up_max_dp[0] = nums[0]

        result = 0

        for i in range(1, len(nums)):
            extended_minimum = min(bottom_up_min_dp[i-1] * nums[i], nums[i], bottom_up_max_dp[i-1] * nums[i])
            #choose to fuckinfg extend this fuck shit dp, or start a new fuck shit

            extended_maximum = max(bottom_up_max_dp[i-1] * nums[i], nums[i], bottom_up_min_dp[i-1] * nums[i])
            #same here

            bottom_up_max_dp[i] = extended_maximum
            bottom_up_min_dp[i] = extended_minimum

            result = max(extended_minimum, extended_maximum, result)

        return result


        """
        2 4 -3 5
        
        2 4 -12
        2 8 -3
        """










