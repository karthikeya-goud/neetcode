#https://neetcode.io/problems/duplicate-integer/question


from typing import List

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        def sol1():
            '''
                picking one element and counting 
                if count is >1 return True

                # N*N , 1
            '''

            for n in nums:
                c=0
                for i in nums:
                    if n==i:
                        c+=1
                
                if c>1:
                    return True
            return False
        
        def sol2():
            '''
             sort the array ,
             
             now keep index at 1 ,check with previous index 
                if matches return True else increment the index 
            
            NlogN+N, N(for merge sort)
            '''

            nums1=nums.copy()
            nums1.sort()#NlogN

            for i in range(1,len(nums1)): #N
                if nums1[i-1]==nums1[i]:
                    return True
            return False

            '''
            l,r=0,1

            while r<len(nums1): #N
                if nums1[l]==nums1[r]:
                    return True
                
                l+=1
                r+=1
            return False
            '''
        
        def sol3():

            '''
                we take a set , 
                i element is ot present in set , add to set
                else return True (duplicate found)

                N,N(for set)
            '''

            s=set()
            for i in nums: #N
                if i in s:
                    return True
                s.add(i)
            return False
        
        def sol4():
            '''
             add elements in set and check length

             N, N
            '''

            return len(set(nums)) != len(nums)
        return sol4()
