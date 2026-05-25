#include <stdio.h>
#include <string.h>

int lengthOfLongestSubstring(char *s) {
    int n = strlen(s);
    if (n == 0) return 0;

    int max = 0;
    for (int i = 0; i < n; i++) {
        int l = 1;
        while ((l + i < n) && (strchr(s + i, s[i + l]) == NULL || strchr(s + i, s[i + l]) - (s + i) >= l)) {
            l++;
        }
        if (l > max) {
            max = l;
        }
    }
    return max;
}

