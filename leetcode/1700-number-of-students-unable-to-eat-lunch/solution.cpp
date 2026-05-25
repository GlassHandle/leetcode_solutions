#include <iostream>
#include <queue>
#include <vector>

using namespace std;

class Solution {
public:
    int countStudents(vector<int>& students, vector<int>& sandwiches) {
        queue<int> q;
        for (int student : students) {
            q.push(student);
        }
        
        int unableToEat = 0, index = 0;
        
        while (!q.empty() && unableToEat < q.size()) {
            if (q.front() == sandwiches[index]) {
                q.pop();
                index++;
                unableToEat = 0;
            } else {
                q.push(q.front());
                q.pop();
                unableToEat++;
            }
        }
        
        return q.size(); 
    }
};