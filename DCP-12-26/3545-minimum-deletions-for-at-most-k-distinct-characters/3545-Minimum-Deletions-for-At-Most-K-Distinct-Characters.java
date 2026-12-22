import java.util.Arrays;

class Solution {
    public int minDeletion(String s, int k) {
        int[] freq = new int[26];
        int distinct = 0;

        // Count frequencies and track distinct characters
        for (int i = 0; i < s.length(); i++) {
            int idx = s.charAt(i) - 'a';
            if (freq[idx] == 0) {
                distinct++;
            }
            freq[idx]++;
        }

        // Already within the allowed distinct character limit
        if (distinct <= k) {
            return 0;
        }

        // Sort frequencies ascending (0s stay at the front)
        Arrays.sort(freq);

        int toRemove = distinct - k;
        int deletions = 0;

        // Skip leading zeros and sum the smallest `toRemove` non-zero frequencies
        for (int count : freq) {
            if (count == 0) {
                continue;
            }
            deletions += count;
            toRemove--;
            if (toRemove == 0) {
                break;
            }
        }

        return deletions;
    }
}