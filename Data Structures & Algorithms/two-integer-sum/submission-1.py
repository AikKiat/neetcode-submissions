class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        maintain a hashmap that contains the number, and then the target. Then iterate through this array and try to find a pair whereby for a given number, we check that its target also exists witin the array and that the index is not the same as this number that we are currently finding a pair (target) for.
        """

        targets = {}

        for i in range(len(nums)):
            amount_to_hit = target - nums[i]

            if amount_to_hit in targets.keys() and targets[amount_to_hit][1] != i:
                return [targets[amount_to_hit][1], i]
            
            else:
                targets[nums[i]] = (amount_to_hit, i)