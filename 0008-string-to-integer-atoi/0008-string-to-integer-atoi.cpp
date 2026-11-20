class Solution {
public:
    int myAtoi(string s) {
        unordered_map<char, int> digits = {
            {'1', 1}, {'2', 2}, {'3', 3}, {'4', 4}, {'5', 5},
            {'6', 6}, {'7', 7}, {'8', 8}, {'9', 9}, {'0', 0}};
        int isNegative = 1;
        bool ignoreFirst = false;
        s = s.erase(0, s.find_first_not_of(' '));
        s = s.erase(s.find_last_not_of(' ') + 1);
        if (s[0] == '-') {
            isNegative = -1;
            ignoreFirst = true;
        } else if (s[0] == '+')
            ignoreFirst = true;
        long long result = 0;

        for (int i = 0; i < s.size(); i++) {
            if (ignoreFirst && i == 0)
                continue;
            long long limit = (isNegative == -1) ? 2147483648LL : INT_MAX;

            if (digits.find(s[i]) != digits.end()) {
                cout << digits[s[i]] << endl;
                int digit = digits[s[i]];
                if (result > limit / 10 ||
                    (result == limit / 10 && digit > limit % 10)) {
                    return isNegative == -1 ? INT_MIN : INT_MAX;
                }

                result = result * 10 + digit;
            } else
                break;
        }
        result = result * isNegative;
        return result;
    }
};