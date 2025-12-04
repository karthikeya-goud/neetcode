#https://neetcode.io/problems/two-integer-sum/question


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        
        def sol1():
            '''
             same as problem statement pick i , check from i+1 to N

             N*N , 1
            '''
            for i in range(len(nums)): #N
                for j in range(i+1,len(nums)): #N

                    if nums[i]+nums[j]==target: #1
                        return [i,j]
            
            return None
        
        def linear_search(x,rev=False):
            if rev:
                for i in range(len(nums)-1,-1,-1):
                    if nums[i]==x:
                        return i
            for i in range(len(nums)):
                if nums[i]==x:
                    return i
            return None
        
        def sol2():
            '''
            sort the array
            keep p1=0 , p2 = at last
            we know p1+p2 < target then move p1+=1
            if p1+p2>k then move p2-=1 
            if p1+p2 == target give the result

            due to sorting indexes are gone
            so searching in the main array by linear searching and ,for repeated numbers searching from reverse
            
            NlogN + N+((N+N+2log2)) only once when matched , N

            so NlogN + N , N   
            '''

            a = nums.copy()

            a.sort() # NlogN

            p1=0
            p2=len(nums)-1

            while p1<p2: #N
                s=a[p1]+a[p2]
                if target == s:
                    x=[linear_search(a[p1]),linear_search(a[p2],rev=True)] #N+N
                    x.sort() # 2log2
                    return x
                
                elif s<target:
                    p1+=1
                else:
                    p2-=1
            return None
        
        

        def sol3():
            '''
            we know a+b = k
            b=k-a

            so sort the array and do binary search for b in sorted array

            NlogN + N* logN + ( N+N + 2log2 ) , N

            NlogN + NlogN + N , N
            '''

            a = nums.copy()
            a.sort() # NlogN , N

            def binary_search(x,l): # logN

                h=len(a)-1
                while l<=h:
                    m=(l+h)//2

                    if a[m]==x:
                        return True
                    
                    elif a[m]<x:
                        l=m+1
                    else:
                        h=m-1
                return False
            
            for i in range(len(a)): # N

                b = target - a[i]
                if binary_search(b,i): # logN
                    x=[linear_search(a[i]),linear_search(b,rev=True)] #N+N
                    x.sort() # 2log2
                    return x
            
            return None

        def sol4():
            '''
            to reduce searching we can use hash map

            N,N

            '''

            hm={}

            for i,x in enumerate(nums): #N
                b = target - x
                if b in hm:
                    return [hm[b],i]
                hm[x]=i
            
            return None


        return sol4()