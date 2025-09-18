import pandas as pd
import numpy as np
from collections import deque, defaultdict
import collections

class LegislativeGraph:
    def __init__(self, csv_file_path, seed_act="Mental Health (Compulsory Assessment and Treatment) Act 1992"):
        self.csv_file_path = csv_file_path
        self.seed_act = seed_act
        self.act_to_number = {}  # Dictionary: act_name -> node_number
        self.number_to_act = {}  # Dictionary: node_number -> act_name
        self.adjMatrix = None
        self.size = 0
        
        self.load_data()
        self.build_node_dictionary()
        self.initialize_adjacency_matrix()
        self.build_adjacency_matrix()
    
    def load_data(self):
        self.df = pd.read_csv(self.csv_file_path)
    
    def build_node_dictionary(self):
        self.act_to_number[self.seed_act] = 0
        self.number_to_act[0] = self.seed_act
        current_number = 1
        
        all_acts = set(self.df['Source'].unique()) | set(self.df['Target'].unique())
        
        for act in all_acts:
            if act != self.seed_act and act not in self.act_to_number:
                self.act_to_number[act] = current_number
                self.number_to_act[current_number] = act
                current_number += 1
        
        self.size = len(self.act_to_number)
   
    def initialize_adjacency_matrix(self):
        self.adjMatrix = np.zeros((self.size, self.size), dtype=int)
        print(f"Initialized {self.size}x{self.size} adjacency matrix")
    
    def build_adjacency_matrix(self):
        for _, row in self.df.iterrows():
            source_act = row['Source']
            target_act = row['Target']
            
            source_num = self.act_to_number.get(source_act)
            target_num = self.act_to_number.get(target_act)
            
            if source_num is not None and target_num is not None:
                self.adjMatrix[source_num][target_num] = 1
             
        print(f"Built adjacency matrix with {np.sum(self.adjMatrix)} edges")
    
    def get_node_number(self, act_name):
        return self.act_to_number.get(act_name, -1)
    
    def get_act_name(self, node_number):
        return self.number_to_act.get(node_number, "Unknown")
    
    def print_matrix(self, max_rows=31, max_cols=31):
        print("\nAdjacency Matrix:")
        print(" " * 4, end="")
        
        for j in range(min(self.size, max_cols)):
            print(f"{j:3}", end=" ")
        print()
        
        for i in range(min(self.size, max_rows)):
            print(f"{i:2}:", end=" ")
            for j in range(min(self.size, max_cols)):
                print(f"{self.adjMatrix[i][j]:3}", end=" ")
            if self.size > max_cols:
                print("...", end="")
            print()
        
        if self.size > max_rows or self.size > max_cols:
            print(f"(Matrix truncated: {self.size}x{self.size})")
    
    def print_node_dictionary(self, max_entries):
        print("\nNode Dictionary (first few entries):")
        for i, (act, number) in enumerate(self.act_to_number.items()):
            if i >= max_entries:
                print(f"... and {len(self.act_to_number) - max_entries} more")
                break
            print(f"  {number:3}: {act}")
    
    
    
    def bfs_layer_counts(self,start_node):
        num_vertices = len(self.adjMatrix)
        visited = [False] * num_vertices
        queue = collections.deque()
        layer_counts = []

        queue.append(start_node)
        visited[start_node] = True
        queue.append(None)
     
        current_layer_count = 0
        
        while queue:
          
            current_vertex = queue.popleft()

            if current_vertex is None:
                layer_counts.append(current_layer_count)
                current_layer_count = 0
                if queue:  
                    queue.append(None)
                continue

            current_layer_count += 1

            for neighbor_index in range(num_vertices):
                if self.adjMatrix[current_vertex][neighbor_index] == 1 and not visited[neighbor_index]:
                    visited[neighbor_index] = True
                    queue.append(neighbor_index)
        
        return layer_counts
            
def main():
    
    csv_file = "cleaned_edge_list.csv"  
    seed_act = "Mental Health (Compulsory Assessment and Treatment) Act 1992"
    
    print("=== Legislative Network Analysis ===")
    graph = LegislativeGraph(csv_file, seed_act)
    
    graph.print_node_dictionary(max_entries=31)
    graph.print_matrix(max_rows=31, max_cols=31)
    
   
    layer_counts = graph.bfs_layer_counts(0)
    print("\nNodes per layer (BFS from seed act):")
    for layer, count in enumerate(layer_counts):
        print(f"  Layer {layer}: {count} nodes")
    
    

if __name__ == '__main__':
    main()