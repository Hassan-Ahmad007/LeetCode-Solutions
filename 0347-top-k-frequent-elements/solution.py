class Solution(object):
    def topKFrequent(self, nums, k):
        dic = {}
        lis = []
        for i in nums:
          if i in dic.keys():
            dic[i] += 1
          else:
            dic[i] = 1
        for i in range(0,k):
         max_key = max(dic, key=dic.get)
         lis.append(max_key)
         dic.pop(max_key)
        return lis
        
