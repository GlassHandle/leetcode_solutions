class Solution:
    def maximumLength(self, nums: List[int]) -> int:
        all_even=0
        all_odd=0
        alt=0
        alt_count=0
        for num in nums:
            if num%2==0:
                all_even+=1
            else:
                all_odd+=1
            if not alt:
                alt=num
                alt_count+=1
            elif num%2!=alt%2:
                alt=num
                alt_count+=1
        return max(all_even,all_odd,alt_count)