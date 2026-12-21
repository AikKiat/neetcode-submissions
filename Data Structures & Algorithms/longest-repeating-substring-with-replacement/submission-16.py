class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        Given a string s, only uppercase english characters, integer k
        choose up to k characters and replace them, with any uppercase english char.
        Therefore after making k replacements return the longest substring containing only one distinct character.

        Ideas:
        - replacing with any character --> k characters can be changed.
        XYYX
        - Try the most frequent chracter within an substring and make it the source to which all other characters should be replaced to.
        - We can maintain a sliding windows that moves from left to right, within each substring we update the frequency list and take note of the most frequent character --> therefore, the number of characters that differ from this most frequent character and need to be replaced must be total substring length - freq of most frequent character in substring --> if this difference is > k, then it is not possible to consider this character. 
        - Update the maximum result each time.

        Pseudocode:
        letter_frequencies = {}
        left = 0
        for right from 0 to end of s:
            letter_frequencies[s[i]] += 1
            #find the most frequent letter's count/frequency, and take difference
            diff = (right - left) - max of letter_frequencies.keys()
            if diff <= k:
                update result

        return result
        """

        letter_freqs = {}
        left = 0
        result = 0

        for right in range(0, len(s)):
            if s[right] in letter_freqs.keys():
                letter_freqs[s[right]] += 1
            else:
                letter_freqs[s[right]] = 1
            
            
            
            difference = (right - left+1) - max(letter_freqs.values())
            if difference <= k:
                result = max(right - left+1, result)
            else:
                letter_freqs[s[left]] -= 1
                left += 1

        return result

        """
        Rundown:
        A A A B A B B
        l
                    r

        """







