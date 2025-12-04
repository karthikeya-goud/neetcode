#https://neetcode.io/problems/is-anagram/question


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s)!=len(t): return False

        
        def sol1():
            '''
                pick one string, check each char in other string
                mark it by linear searching

                M*N + N , N

            '''

            temp = [False]*len(t)#N

            for ch in s:#M
                is_marked = False
                for i in range(len(t)): #N
                    if t[i]==ch and temp[i] is False:
                        temp[i]=True
                        is_marked=True
                        break
                
                if not is_marked:
                    return False
            
            return all(temp) #N
        
        def sol2():
            '''
            create a hashmap, store count of str1, 
            decrement the hashmap count by seeing str2 
            if hashmap key have values 0 then it is anargram

            mostly the lenght will be same M=N

            N+N+N, N
            in precise

            M+N+len(set(M+N)), len(set(M+N))
            '''
            hm={}

            for i in s: #M
                hm[i] = hm.get(i,0)+1
            
            for i in t: #N
                hm[i] = hm.get(i,-1)-1
            
            for i in hm:# len(set(M+N))
                if hm[i]!=0: return False
            
            return True
        
        def sol3():
            '''
            create a count array for alphabets

            for str1 increment the aplhabets count by 1
            for str2 decrement count by 1
            now check count array elemnts all should be zero else return False

            M+N+26 , 26
            '''
            ca=[0]*26 # alphabets count array

            for i in s: #M
                ca[ord(i)-97]+=1
            
            for i in t:#N
                ca[ord(i)-97]-=1
            
            for i in range(26):#26
                if ca[i]!=0:return False
            
            return True
        
        def sol4():
            '''
             sort the 2 strings,
             keep two pointer at start of 2 strings , check one by one

             MlogM+NlogN+M , M + N (for merge sort)
            '''
            s1 ,s2 = list(s), list(t)
            s1.sort(), s2.sort() # MlogM , NlogN

            for i in range(len(s1)): # M
                if s1[i]!=s2[i]:
                    return False
            
            return True
        
        return sol4()
