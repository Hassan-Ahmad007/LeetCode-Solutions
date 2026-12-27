class Solution(object):
    def containsDuplicate(self, nums):
        num_size = len(nums) 
        non_dup=set(nums)
        set_size=len(non_dup)
        if set_size < num_size:
            return True
        else:
            return False
           


        
    
        
