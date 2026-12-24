class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        """
        Given an integer array coins, an integer amount representing the target amount of money, we want to return the fewest number of coins that are needed to make up that exact targer amount. If not possible return -1

        [1,5,10] amt = 12
        ans --> 3

        Ideas:
        1 2 3 4 5 6 7 8 9 10 11 12
        1 2 3 4 1 2 3 4 5 2.  2. 3 (ans)

        **Use a bottom-up DP approach, and incrementally build up a running compilation of target amounts to hit by increments of 1. For each target amount we calculate its minimum amount of coins that to which it can be satisfied. Thus, for a new given target, we first subtract alternatively, from the coins array, each varied dollar coin value and find out given if we are using this dollar coin value, what is the next follow up minimum amt of coins to satisfy the remaining result? For exp ---> target of 11 --> consider using coin 1 in the equation first --> gives 11-1 = 10 --> from the above, the minimum to hit 10 is 2 coins so the cumulative total is 2+1 = 3. However, now consider 10 --> 11 - 10 = 1 and minimum to hit 1 is 1. Hence, overall the minimum number of coins satisfying target amt of 11 is 2.    
        Eqn: min for slot = min(bottom_up_dp_array[target - coin_amt] + 1, current)
        --> the repeat this for all possible coins in coins array

        --> After iteration to the end of our bottom_up_dp_array, the last index value is minimum number coin change for original targeted amount.

        Edge case:
        if the amount is 0, just return 0
        """

        if amount == 0:
            return 0


        MAX_VALUE = float('inf')

        bottom_up_dp_array = [MAX_VALUE] * (amount+1) 
        #12 different slots, and the first slot signifies a target value (to hit) of just 1 

        for i in range(1, len(bottom_up_dp_array)):
            for coin in coins:
                remaining_target = i - coin
                if remaining_target == 0: 
                    #means we have achieved the best possible scenario, meaning one atomic coin in the coins array can actually satisfy this target. So, this is the absolute minimum given this target amt and we cannot go lower than that anymore.
                    bottom_up_dp_array[i] = min(1, bottom_up_dp_array[i])
                    break

                elif remaining_target > 0:
                    bottom_up_dp_array[i] = min(bottom_up_dp_array[remaining_target] + 1, bottom_up_dp_array[i])
                else:
                    continue #we cannot use this coin

        if bottom_up_dp_array[-1] == float('inf'):
            return -1

        return bottom_up_dp_array[-1]


        """
        Rundown:

        1 5 10

       - - - - - - - - - - - - - 
         1 2 3 4 1 2 3 4 5 2 2 3 
        """
            






        