class Solution(object):
    def twoSum(self, nums, target):
        num_size=len(nums)
        num_dict={}

        for i in range(num_size):
            diff=target-nums[i]
            if diff in num_dict.keys():
                index_j=num_dict[diff]
                return[index_j,i]
            else:
                num_dict[nums[i]]=i
        print(num_dict)



        
