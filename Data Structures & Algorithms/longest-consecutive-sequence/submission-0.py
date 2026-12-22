class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        We must keep track of the starting number, and find, in the original array whether there is the consecutive number and hence a consecutive number after that. We repeat this until we can find no consecutive numbers, to which we return the length of the longest!

        - Ideas:
        - maintain a set so that queries within this set is O(1). Because, duplicates are inffectual here as we seek to find a consecutive sequence, implying strictly increasing set of numbers and not simply non-decreasing.
        """

        set_nums = set(nums)
        result = 0

        for unique_num in set_nums:
            #first, check if its a starting number of a consecutive sequence. If it is not we want to skip it first as we will eventually come back to it, after we have linked the chain of consecutive numbers through finding the associated starting number.

            if unique_num - 1 in set_nums:
                continue

            else:
                length = 1 #length should be 1, not 0!! Becuase we are already considering this starting number for this new potential sequence!!!

                #this number is a starting number. Iterate until we cannot find anymore consecutive numbers and hence update the length of our longest tally
                
                while unique_num + 1 in set_nums:
                    length += 1
                    unique_num += 1


                result = max(length, result)


        return result






        