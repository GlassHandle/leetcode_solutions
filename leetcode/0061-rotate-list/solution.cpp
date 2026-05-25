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
    ListNode* rotateRight(ListNode* head, int k) {
        if (head==nullptr || k==0){
            return head;
        }
        int count=1;
        ListNode* temp=head;
        while (temp->next!=nullptr){
            temp=temp->next;
            count+=1;
        }
        temp->next=head;
        int no=count;
        temp=head;
        k=k%count;
        int stepsToNewHead = count - k;
for (int i = 1; i < stepsToNewHead; i++) {
    temp = temp->next;
}
        ListNode* tem=temp->next;
        temp->next=nullptr;
        return tem;
    }
};