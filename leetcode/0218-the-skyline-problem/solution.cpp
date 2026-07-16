class Solution {
public:
    vector<vector<int>> getSkyline(vector<vector<int>>& buildings) {
        //coded in python converted to cpp :)
    //     class Solution:
    // def getSkyline(self, buildings: List[List[int]]) -> List[List[int]]:
    //     he=[]
    //     heapq.heapify_max(he)
    //     ans=[]
    //     j=buildings[0][0]
    //     prev_height=0
    //     all_changes=[]
    //     for i in buildings:
    //         all_changes.append([i[0],"add",[i[2],i[0],i[1]]])
    //         all_changes.append([i[1],"remove",[i[2],i[0],i[1]]])
    //     all_changes.sort()
    //     for i in all_changes:
    //         prev_height2=0
    //         if i[1]=="add":
    //             heapq.heappush_max(he,i[2])
    //             temp=heapq.nlargest(1,he)
    //             if temp[0][0]>=prev_height:
    //                 prev_height2=temp[0][0]
    //         else:
    //             while he and heapq.nlargest(1,he)[0][2]<=i[0]:
    //                 heapq.heappop_max(he)
    //             temp=heapq.nlargest(1,he)
    //             if temp:
    //                 prev_height2=temp[0][0]
    //             else:
    //                 prev_height2=0
    //         if prev_height!=prev_height2:
    //             ans.append([i[0],prev_height2])
    //         prev_height=prev_height2
    //     final_ans=[]
    //     for i in range(len(ans)):
    //         if i<len(ans)-1 and ans[i][0]==ans[i+1][0]:
    //             continue
    //         final_ans.append(ans[i])
    //     return final_ans
        using BuildingInfo=vector<int>;
        priority_queue<BuildingInfo> he;
        vector<vector<int>> ans;
        int prev_height=0;
        vector<tuple<int,string,BuildingInfo>> all_changes;
        for(auto &b:buildings){
            all_changes.push_back({b[0],"add",{b[2],b[0],b[1]}});
            all_changes.push_back({b[1],"remove",{b[2],b[0],b[1]}});
        }
        sort(all_changes.begin(),all_changes.end());
        for(auto &event:all_changes){
            int x=get<0>(event);
            string type=get<1>(event);
            BuildingInfo info=get<2>(event);
            int prev_height2=0;
            if(type=="add"){
                he.push(info);
                if(!he.empty()&&he.top()[0]>=prev_height){
                    prev_height2=he.top()[0];
                }
            }else{
                while(!he.empty()&&he.top()[2]<=x){
                    he.pop();
                }
                if(!he.empty()){
                    prev_height2=he.top()[0];
                }else{
                    prev_height2=0;
                }
            }
            if(prev_height!=prev_height2){
                ans.push_back({x,prev_height2});
            }
            prev_height=prev_height2;
        }
        vector<vector<int>> final_ans;
        for(int i=0;i<(int)ans.size();i++){
            if(i<(int)ans.size()-1&&ans[i][0]==ans[i+1][0]){
                continue;
            }
            final_ans.push_back(ans[i]);
        }
        return final_ans;
    }
};