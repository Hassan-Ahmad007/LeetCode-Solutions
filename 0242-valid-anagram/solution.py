class Solution(object):
    def isAnagram(self, s, t):
        s_dict={}
        t_dict={}
        
        for item in s:
            count=0
            if item in s_dict.keys():
                s_dict[item]=s_dict[item] +1
            else:
                s_dict[item]=count +1
        

        for item in t:
            count=0
            if item in t_dict.keys():
                t_dict[item]=t_dict[item] +1
            else:
                t_dict[item]=count +1

        
        if s_dict==t_dict:
            return True
        else:
            return False

                
            

        print(s_dict,t_dict)
        
