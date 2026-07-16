class Solution:
    def largestComponentSize(self, nums: List[int]) -> int:
        def distPrime(arr, allPrimes):
            list1=defaultdict(set)
            for num in arr:
                x=num
                for p in allPrimes:
                    if p*p>x:
                        break
                    if x%p==0:
                        list1[num].add(p)
                        while x%p==0:
                            x//=p
                if x>1:
                    list1[num].add(x)
            return list1
        def sieve(n):
            prime=[True]*(n+1)
            p=2
            while(p*p<=n):
                if(prime[p]==True):
                    for i in range(p*p,n+1,p):
                        prime[i]=False
                p+=1
            allPrimes=[x for x in range(2, n) if prime[x]]
            return allPrimes
        z=sieve(max(nums)+1)
        ans=distPrime(nums,z)
        parent={x:x for x in nums}
        size={x:1 for x in nums}
        def find(x):
            if parent[x]!=x:
                parent[x]=find(parent[x])
            return parent[x]
        def union(a,b):
            pa,pb=find(a),find(b)
            if pa==pb:
                return
            if size[pa]<size[pb]:
                pa,pb=pb,pa
            parent[pb]=pa
            size[pa]+=size[pb]
        prime_to_nums=defaultdict(list)
        for num, primes in ans.items():
            for p in primes:
                prime_to_nums[p].append(num)
        for p in prime_to_nums:
            arr=prime_to_nums[p]
            for i in range(1, len(arr)):
                union(arr[0],arr[i])
        cnt=Counter()
        for num in nums:
            cnt[find(num)]+=1
        return max(cnt.values())