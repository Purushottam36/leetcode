import java.util.HashMap;
import java.util.Map;

class Solution {
    public String kthDistinct(String[] arr, int k) {
        //Map each string to its occurrence count
        Map<String, Integer> counts = new HashMap<>();
        for (String s : arr) {
            counts.put(s, counts.getOrDefault(s, 0) + 1);
        }
        
        //Loop through the original array to preserve order
        for (String s : arr) {
            // A string is distinct if it only appears once
            if (counts.get(s) == 1) {
                k--; // Decrement k toward our target
                
                // Return the string once we reach the kth distinct element
                if (k == 0) {
                    return s;
                }
            }
        }
        
        // Step 3: Return empty string if fewer than k distinct strings were found
        return "";
    }
}