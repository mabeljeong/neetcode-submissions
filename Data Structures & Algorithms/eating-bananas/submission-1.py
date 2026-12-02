class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        '''
        low = 1, high = max(piles) --> this is always h = len(piles) 
        if mid can make it (= k hr is less or equal to h) then the right half can all make it and k becomes bigger..., so the window becomes low = 1 high = mid-1 
        if mid can't make it(= k hr is greater than h) the left half can't all make it so the window becomes low = mid+1 high = max(piles)
        '''
        from math import ceil
        
        low, high = 1, max(piles)

        while low <= high: 
            rate = (low + high) // 2    
            cur_hr = 0 
            for p in piles: 
                cur_hr += ceil(p/rate)
            #if this works then 
            if cur_hr <=h: 
                low, high = low, rate - 1 
            #else 
            else: 
                low, high = rate + 1, high
            
        return low


        