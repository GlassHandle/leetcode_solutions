/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode(int x) : val(x), next(NULL) {}
 * };
 */
class Solution {
public:
    ListNode *getIntersectionNode(ListNode *headA, ListNode *headB) {
        ListNode* w=headB;
    while (headA !=nullptr){
        while (w !=nullptr){
        if(headA==w){
            return headA;
        }
            w=w->next;
        }
        headA=headA->next;
        w=headB;
    }
    return 0;
}
};