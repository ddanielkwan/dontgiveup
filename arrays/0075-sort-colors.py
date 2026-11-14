# Given an array nums with n objects colored red, white, or blue, 
# sort them in-place so that objects of the same color are adjacent, 
# with the colors in the order red, white, and blue.

# We will use the integers 0, 1, and 2 to represent the color red, white, and blue, 
# respectively.

# You must solve this problem without using the library's sort function.

 

# Example 1:

# Input: nums = [2,0,2,1,1,0]
# Output: [0,0,1,1,2,2]
# Example 2:

# Input: nums = [2,0,1]
# Output: [0,1,2]

#use THREE POINTERS 
class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        #0 red
        #1 white
        #2 blue

        #we can't simply have two pointers both at beginning because,
        #  we also need to check whether the swap is equal 
        # to another element

        #use 3 pointers

        ptr = 0 #used to iterate
        red = 0 #set red as beginning oflist
        blue = len(nums) - 1 #set blue at end of list


        while ptr <= blue:#iterate til blue because it will be sorted until then

            if nums[ptr] == 0 : #if current element is red move to front (safe) because we already compared all before
                nums[red], nums[ptr] = nums[ptr], nums[red]
                red += 1
                ptr += 1
            elif nums[ptr] == 2: #if current element is blue, we swap with pointer,
                #but not safe yet because we don't know what value the one we justswapped wiht is
                #don't increment ptr yet
                #let next iteration handle
                nums[blue], nums[ptr] = nums[ptr], nums[blue]
                blue -= 1
            else:
                ptr += 1
                






