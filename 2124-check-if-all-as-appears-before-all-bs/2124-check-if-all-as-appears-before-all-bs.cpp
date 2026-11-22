class Solution {
public:
    bool checkString(string s) {
        bool bArrived=false;
        for(int i=0;i<s.size();i++){
            if (s[i] == 'b' && !bArrived){
                bArrived =true;
            }
            if (bArrived && s[i]== 'a'){
                return false;
            }
        }
        return true;
    }
};