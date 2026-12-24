class Solution:
    def countSubstrings(self, s: str) -> int:
        """
        Given a string s, must return the total number of strings that are palindromes.

        Ideas:
        - Can find all possible substrings, and then for each substring check that it is a palindrome --> however, this is v slow.
        - Hence, we can limit our substrings to character frequencies. 

        - Can iterate over every index, and find out whether a palindrome can originate from that character as the center (odd letter count palindrome)
        - For even numbered letter count palindrome, we can do the expansion from two letters instead --> ....(1)(2).....
                    <----     ---->
        - For both cases, each of them return their own number of valid palindromes. Add both together and we can get our result
        """
        s_list = list(s)

        result = 0

        #odd numbered palindrome
        for center in range(0, len(s_list)):
            offset = 1
            left = center - offset
            right = center + offset
            result += 1

            while left >= 0 and right < len(s_list) and s_list[left] == s_list[right]:
                result += 1
                offset += 1
                left = center - offset
                right = center + offset

        #even numbered palindrome
        for i in range(1, len(s_list)):
            
            #find a starting equal pair of letters
            if s_list[i] != s_list[i-1]:
                continue
            
            offset = 1
            left = i - 1 - offset
            right = i + offset
            result += 1

            while left >= 0 and right < len(s_list) and s_list[left] == s_list[right]:
                result += 1
                offset += 1
                left = i - 1 - offset
                right = i + offset

        return result


        
            

                  
        