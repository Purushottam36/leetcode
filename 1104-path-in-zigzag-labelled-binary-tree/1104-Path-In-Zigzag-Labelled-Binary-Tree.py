class Solution:
    def pathInZigZagTree(self, label: int) -> list[int]:
        path = []
        
        # Determine the 0-indexed depth of the given label (root 1 is at depth 0) 
        depth = label.bit_length() - 1 #gives floor(log2(label))
        
        # Traverse upward from the target node to the root
        while label >= 1:
            path.append(label)
            
            # Calculate the minimum and maximum labels at the current depth
            level_min = 1 << depth          # 2^depth
            level_max = (1 << (depth + 1)) - 1  # 2^(depth + 1) - 1
            
            # Finding the symmetric counterpart on the current row to undo the zigzag reversal,then integer-divide by 2 to get the actual parent in the row above
            label = (level_min + level_max - label) // 2
            depth -= 1
            
        # Reverse the path so it goes from the root (1) down to the target label
        return path[::-1]