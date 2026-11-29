class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        left = 0 
        cnt = {}
        total_best = 0 

        for right in range(len(s)): #right 
            cnt[s[right]]= cnt.get(s[right], 0) + 1 

            replacements = (right - left + 1) - max(cnt.values()) 
            
            while replacements > k:
                cnt[s[left]] -= 1 
                left+= 1 
                replacements = (right - left + 1) - max(cnt.values())

            cur_best = right - left + 1 #sum of counter 
            total_best = max(cur_best, total_best)  
            

        return total_best