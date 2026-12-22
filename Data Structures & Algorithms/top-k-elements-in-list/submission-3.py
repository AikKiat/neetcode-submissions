import heapq
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        We must returh the top k frequent elements.

        Ideas:
        - Use a max heap and add in each item as a tuple denoted by (freq of number, number)
        - Pop from the heap k times and we get the top most frequent elements

        Time Complexity: O(nlog(n))
        """

        #heap solution

        # max_heap = []
        # heapq.heapify(max_heap)

        # #add each unique number to the heap
        # for unique_number in set(nums):
        #     heapq.heappush(max_heap, (-nums.count(unique_number), unique_number))

        # result = []

        # while k > 0:
        #     result.append(heapq.heappop(max_heap)[1])
        #     k -= 1

        # return result

        #Bucket sort
        #creating an array that takes in the count of each number as index, and then the value itself is another array of the actual numbers that HAVE THIS FREQ count. That is how we can obtain the top K. Since the highest frequency a number can theoretically achieve is the length of the array nums itself, that means that our bucket array can be bounded.

        bucket_array = [[] for i in range(len(nums))]

        # #create freq map, using the Counter Class
        # number_freqs = Counter(nums)

        #create freq map just by iterating through nums! (Better implementation, as it avoids wrappers and uses actual logic, updating the freq hashmap as we encounter either new numbers, or additional duplicates of an already seen number to which we increase its count by 1 in the freq hashmap)
        number_freqs = {}
        for num in nums:
            number_freqs[num] = number_freqs.get(num, 0) + 1

        for unique_num in set(nums):
            #obtain the count, put it inside.
            bucket_array[number_freqs[unique_num] -1].append(unique_num) #-1 because of the 0 indexing nature of our bucket_array

        #now, iterate through the bucket_array from behind, add in any elements to a result array and then stop when the len(result) == k

        result = []
        for i in range(len(bucket_array)-1, -1, -1):
            if len(bucket_array[i]) == 0:
                #empty bucket, means no unique_number has that particular freq. skip
                continue
            for unique_number in bucket_array[i]:
                result.append(unique_number)
                k -= 1
                if k == 0: #cannot add anymore
                    break

            if k == 0:
                break
        
        return result



            



        