class Solution {
    public int alternateDigitSum(int n) {
        int ans=0;
        int i=0;
        int rev = 0;
        while (n != 0) {
            int digit = n % 10;
            rev = rev * 10 + digit;
            n /= 10;
        }
        n=rev;
        while (n!=0){
            if (i%2==0){
                ans+=n%10;
            }
            else{
                ans-=n%10;
            }
            n/=10;
            i++;
        }

        return ans;
    }
}