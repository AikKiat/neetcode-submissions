from collections import Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        given an array of strings, we want to group all anagrams together into sublists.

        Ideas:
        we can check each word based on the frequency list of its characters, and words of the same frequency list get into the same group.

        #Counter Solution (Not optimal)
        --> Iterate through the list of words, and compare the Counter of each word, with the Counter frequency of each new word-anagram representative in the anagrams_to_indexes dictionary mapping --> anagram : index in result

        #Making of chracters frequency, and then using a dictionary mapping a 26 element array representing letters a-z --> index in the result array. So this 26 element array representing the letters of a-z gets number ranging from 0 onwards --> the individual elements represent the letter counts of that particular letter which is denoted by index placing (a is index 0, b is index 1, etc.)

        To get numbered index associated with a given letter, we use the ord() method

        """
        # Counter() solution (Time Limit Exceeded)
        # result = []
        
        # anagrams_to_index = {}

        # for word in strs:
        #     has_found = False
        #     for anagram in anagrams_to_index.keys():
        #         if Counter(word) == Counter(anagram):
        #             #this is an anagram we have seen before
        #             result[anagrams_to_index[anagram]].append(word)
        #             has_found = True
        #             break

        #     if has_found == False:
        #         anagrams_to_index[word] = len(result) #new index to add to 
        #         result.append([word])

        # return result


        #Second solution --> Making use of a 26 element array to indicate letter frequency, as the key

        letter_freqs_to_index = {}
        
        result = []

        for word in strs:
            letters_freq_table = [0] * 26
            for char in word:
                letters_freq_table[ord(char) - ord('a')] += 1

            letters_freq_table_tup = tuple(letters_freq_table)
        
            if letters_freq_table_tup in letter_freqs_to_index.keys():
                result[letter_freqs_to_index[letters_freq_table_tup]].append(word)

            else: #new anagram
                letter_freqs_to_index[letters_freq_table_tup] = len(result)

                result.append([word])

        return result




            

            



        