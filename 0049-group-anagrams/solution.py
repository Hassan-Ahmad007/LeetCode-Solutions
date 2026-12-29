class Solution(object):
    def groupAnagrams(self, strs):
        res=defaultdict(list)

        for item in strs:
            count=[0]*26
            for c in item:
                count[ord(c)-ord("a")] += 1
            
            res[tuple(count)].append(item)
    
        return list(res.values())
        
