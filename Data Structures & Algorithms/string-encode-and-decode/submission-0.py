class Solution:

    """
    Ideas:
    - we can try to prepend a character sequence of <digit representing position in original array>;<length of word>;<actual word>

    - <length of word> would allow us to know how many places to iterate until we reach the next word
    """

    def encode(self, strs: List[str]) -> str:
        string_encoded = ""
        for i in range(len(strs)):
            #encode
            length = len(strs[i])
            actual_word = strs[i]
            word_encoded = f"{i};{length};{actual_word}"
            string_encoded += word_encoded

        return string_encoded

    def decode(self, s: str) -> List[str]:

        #now decode
        #find index to fit, and then length makes us know how many places to iterate before we encounter the next word and expect the same decoding logic.
        s_list = list(s)
        result = []
        cursor = 0
        while cursor < len(s_list):

            #1 find the index
            word_index = ""
            while s_list[cursor] != ';':
                word_index += s_list[cursor]
                cursor += 1

            word_index = int(word_index) #word_index found

            #now cursor is at ';'. Move it forward by 1 position
            cursor += 1

            #2 obtain length
            word_length = ""
            while s_list[cursor] != ';':
                word_length += s_list[cursor]
                cursor += 1

            word_length = int(word_length)

            cursor += 1 #skip semicolon

            # 3 iterate through whole word now
            word = ""
            for i in range(word_length):
                word += s_list[cursor+i]

            result.append(word)
            
            cursor += word_length #lands itself at next digit, representing word_index of next word
        
        return result

                

            
