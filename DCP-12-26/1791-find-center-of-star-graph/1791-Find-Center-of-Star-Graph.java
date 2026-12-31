class Solution {
    public int findCenter(int[][] edges) {
        // Since the center connects to every node, it will be present in the first two edges.
        
        // Compare the first node of the first edge against both nodes of the second edge
        if (edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1]) {
            return edges[0][0]; // Return this node as the center
        }
        
        // If not found, the other node from the first edge is the center
        return edges[0][1];
    }
}