class Solution {
public:
    int wiggleMaxLength(vector<int>& nums) {
        int prevDiff=0;
        int nonWiggle=0;
        for(int i=0;i<nums.size()-1;i++){
            int currDif = nums[i+1]-nums[i];
            if (currDif == 0) nonWiggle++;
            if(prevDiff < 0 and currDif < 0)
            nonWiggle++;
            if(prevDiff > 0 and currDif > 0)
            nonWiggle++;
            if(currDif != 0)
            prevDiff=currDif;
        }
        return nums.size()-nonWiggle;

    }
};