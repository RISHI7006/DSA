class Solution {
public:
    string reverseWords(string s) {
        string ans = "";
        string sb = "";

        for (int i = 0; i < s.length(); i++) {
            char ch = s[i];

            if (ch != ' ') {
                sb += ch;
            } 
            else {
                reverse(sb.begin(), sb.end());
                ans += sb;
                ans += " ";
                sb = "";
            }
        }

        reverse(sb.begin(), sb.end());
        ans += sb;

        return ans;
    }
};