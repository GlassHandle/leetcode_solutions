/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution {
public:
    ListNode* reverse(ListNode* head,ListNode* prev,int right,int left){
        ListNode* curr=head;
        ListNode* ne;
        ListNode* tail=head;
        while (left<=right){
            ne=curr->next;
            curr->next=prev;
            prev=curr;
            curr=ne;
            ++left;
        }
        tail->next=curr;
        return prev;
    }
    ListNode* reverseBetween(ListNode* head, int left, int right) {
        if (left==right){
            return head;
        }
        else{
            ListNode* prev=nullptr;
            ListNode* curr=head;
            int count=1;
            while (count<left){
                prev=curr;
                curr=curr->next;
                ++count;
            }
        ListNode* a=reverse(curr,prev,right,left);
        if (prev!=nullptr){
        prev->next=a;
        return head;}
        return a;
        }
    }
};