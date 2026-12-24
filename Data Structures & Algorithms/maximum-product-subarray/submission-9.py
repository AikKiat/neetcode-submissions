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

        # """
        # OLD SOLUTION 
        
        # Tried to use a pointer approach, and then realised that the dp state should reflect only the subarray that contains the latest touched element. This is different from the conventional Bottom UP dp whereby at that point we are taking the maximum procured value, that is not neccesarily including the latest iterated/covered index. Therefore, we need another final result variable to keep track of hence the latest result we actually covered. This comes as we narrow the selection to: expanding the current subarray, or abandoning it entirely and choosing to start a new one. But still fails cus the choice of updating just 1 bottom up dp array leads to a greedy-like solution where we just choose the larger of values, and then not take note that a previous smaller value now, could be potentially larger.

        # nums=[-4,1,-3,1,-2,10]
        # Your Output

        # 12
        # Expected Output

        # 60

        # For exp above: at the index of 1 --> | -4, 1 | we want to choose whether or not to expand our window to cover more ground, and -4 * 1 * -3 becomes 12. So we pick 12, to expand over starting a new window at the index of 2 which is -3 itself. However, -3 can potentially multiply by -2 then 10 to become 60

        # """

        # #Edge case: nums.length = 1 so just return the nums[0] itself
        # if len(nums) == 1: return nums[0]

        # pointer = 0
        # bottom_up_dp_array = [-float('inf')] * len(nums) 
        # bottom_up_dp_array[0] = nums[0]

        # num_negatives = 0
        # for num in nums:
        #     if num < 0:
        #         num_negatives += 1

        # if nums[0] < 0:
        #     num_negatives -= 1

        # result = bottom_up_dp_array[0]

        # #basically, the final result at the end of this bottom_up_dp_array represents the largest subarray product we can obtain.

        # for i in range(1,len(nums)):

        #     extended = nums[i] * bottom_up_dp_array[i-1]

        #     if extended < 0:

        #         if nums[i] < 0:
        #             num_negatives -= 1
    
        #         if num_negatives > 0:
        #             bottom_up_dp_array[i] = extended
        #         else:
        #             bottom_up_dp_array[i] = nums[i]
                
        #     else:
        #         bottom_up_dp_array[i] = max(extended, nums[i])

        #         if nums[i] < 0:
        #             num_negatives -= 1

        #     result = max(bottom_up_dp_array[i], result)

        # return result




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










