class Solution:
    def trap(self, height: List[int]) -> int:
        """
        non-negative integers height, and we want to calculate how much rain, or how many "blocks" of rain we can trap.

        Ideas:

        This problem is charactherised by taking note that we can only trap as much rainwater as the minimum of the left or right heights allow. So, for a give index position, what is the maximum of the heights to the left, and the maximum of the heights to the right?
      - Take those two down, take the minimum of the two and then subtract this minimum by the already existing amount of "solid blocks" of ground at this particular index position. The difference is hence more how many more "blocks", this time, of rainwater, that we can trap at this particular index position.  
        """

        maximum_left = [0] * len(height)
        maximum_right = [0] * len(height)

        #calculate maximum_left
        maximum_left[0] = height[0]
        for i in range(1, len(height)):
            maximum_left[i] = max(maximum_left[i-1], height[i])

        #calculate maximum right
        maximum_right[len(maximum_right)-1] = height[len(height)-1]
        for i in range(len(height)-2, -1, -1):
            maximum_right[i] = max(maximum_right[i+1], height[i])

        #now, calculate how much rainwater we can store across the entire array iteration!
        result = 0
        for i in range(len(height)):
            height_up_till_we_can_store = min(maximum_left[i], maximum_right[i])
            difference = height_up_till_we_can_store - height[i] #height[i] represents current amount of solid ground we have beneath our feet, on top of which we collect, gather rainwater
            result += difference

        return result


        #Time Complexity: O(n)
        #Space Complexity: O(2*n)



        