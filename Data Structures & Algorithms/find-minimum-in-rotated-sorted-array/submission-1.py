class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
        Array of 1 2 3 4 5 6 becomes:
        3 4 5 6 1 2

        Ideas:
        - We can see that the number line of ascensions are broken into two separate but each intrinsically continuous streams.

        - Must find the minimum element.

        - So, first:
            - Find the right non-decreasing portion / increasing portion of this array.
            - Within that portion we can conduct the same binary search to obtain the minimum.
        3 4 5 6 1 2
        l.  m     r
        --> m > r, m < l --> l,m on one portion, r on another. At this point r denotes maximum of one of the portions. if r < l, then we know we have to shift to the r portion. anything between l and m are the wrong portion. So, bring l = m + 1.
        3 4 5 6 1 2
              l.  r
        --> now, m < r so m is correct. l > m, so l is STILL in the wrong portion because if l is in the right portion should be l <= m <= r.
        --> So l = m + 1
        3 4 5 6 1 2
                l r
        when l <= m <= r --> return l.

        if l < r at the start --> then l is in the right portion and we just need to return l.

        5 0 1 2 3 4
        l.  m     r
        """

        l, r = 0, len(nums)-1

        #if l < r, then l is in the right portion and we just need to return l
        if nums[l] < nums[r]:
            return nums[l]

        while l < r:

            middle = (l + r) // 2

            if nums[l] > nums[r]:
    
                #middle is > r. Middle, l are in the wrong portion
                if nums[middle] > nums[r]:
                    l = middle + 1 #shift l entirely.
                
                elif nums[middle] < nums[r]:
                    l += 1

            elif nums[l] < nums[r]:
                r = middle

        return nums[l]

        """
        Rundown:
        3 4 5 6 1 2
              l m 
                r
                l

        4 5 0 1 2 3
        l   m     r
            l m   r
            l r

        9 -5 -2 0 3
        l     m   r
            
        """


















