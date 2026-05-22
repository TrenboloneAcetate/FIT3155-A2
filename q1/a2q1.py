class Node:
    def __init__(self):
        self.children = {} # Can have multiple branches out with different chars, so dict is used. Already stores edges 
        self.suffix_link = None # Internal nodes can have suffix links 



class Edge:
    def __init__(self, start_i, end_i, child):
        self.end_i = end_i
        self.start_i = start_i
        self.child = child # Points to a child 

# atm, just a naive suffix tree algorithm, unoptimised, now need to add Ukkonen's rules. 
def ukkonen(txt):
    txt = txt + "$"

    root = Node()
    root.suffix_link = root # Empty, so suffix link of empty string can just be itself

    global_end = [0] # globalEnd. Shared end value for all leafs 
    last_j = 0

    for i in range(0, len(txt)): # Separate phase and suffix start pos
        global_end[0] = i # Leaf edges end at i
        rule_3 = False 

        for j in range(last_j, i + 1): # Extension
            curr_node = root 
            curr_pos = j # Where to insert
        
            while curr_pos <= i: # Phase i, txt[j... i] (including i)
                if txt[curr_pos] not in curr_node.children:
                    edge = Edge(curr_pos, global_end, Node())
                    curr_node.children[txt[curr_pos]] = edge 

                    if type(edge.end_i) == list:
                        edge_end = edge.end_i[0]
                    else: 
                        edge_end = edge.end_i

                    print("Edge: ", curr_pos, "Start and End Index: ", curr_pos, " ", edge_end, " Substring: ", txt[edge.start_i: edge_end + 1])
                    break
                else:
                    existing_edge = curr_node.children[txt[curr_pos]]
                    existing_start = existing_edge.start_i
                    old_end = existing_edge.end_i # Save old end 

                    if type(existing_edge.end_i) == list: # Check whether list or not 
                        existing_end = existing_edge.end_i[0]
                    else: 
                        existing_end = existing_edge.end_i

                    #existing_end = existing_edge.end_i
                    existing_child = existing_edge.child
                    match_len = 0 

                    print("Extension j: ", j, "phase i: ", i)
                    print("Existing edge: ", txt[existing_edge.start_i: existing_end + 1])
                    print("Curr extension: ", txt[curr_pos: i + 1])
                    while existing_start <= existing_end and curr_pos <= i and txt[existing_start] == txt[curr_pos]: # Stop at i 
                        match_len += 1
                        curr_pos += 1
                        existing_start += 1

                    if curr_pos > i: # Matched all of txt[j... i], already represented/exists
                        rule_3 = True 
                        break # Rule 3, do nothing 

                    if match_len == existing_end - existing_edge.start_i + 1: # Checking for full match
                        curr_node = existing_edge.child
                        continue

                    last_match = existing_edge.start_i + match_len - 1 # Rule 2 alternate. Split at mismatch
                    print("Match length:", match_len)
                    print("Last matched index:", last_match)

            
                    new_internal_node = Node()
                    new_edge = Edge(curr_pos, global_end, Node())
                    old_edge = Edge(last_match + 1, old_end, existing_child)

                    existing_edge.end_i = last_match
                    new_internal_node.children[txt[curr_pos]] = new_edge
                    new_internal_node.children[txt[last_match + 1]] = old_edge
                    existing_edge.child = new_internal_node 

                    print("Internal children:", new_internal_node.children.keys())

                    break
            if rule_3 == True: 
                break
        if rule_3 == True:
            last_j = j
        else:
            last_j = i + 1

ukkonen("abcab")
