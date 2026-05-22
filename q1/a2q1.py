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

    #first_edge = Edge(0, len(txt) - 1, Node())
    #second_edge = Edge(1, len(txt) - 1, Node())
    #third_edge = Edge(2, len(txt) - 1, Node())

    #root.children[txt[0]] = first_edge # First outgoing edge 
    #print("Children of root: ", root.children.keys())
    #print("Edge 0, Start Index: ", str(first_edge.start_i) + " End Index: ", str(first_edge.end_i))
    #print("Substring: ", txt[first_edge.start_i: first_edge.end_i + 1])

    #root.children[txt[1]] = second_edge
    #print("Children of root: ", root.children.keys())
    #print("Edge 1, Start Index: ", str(second_edge.start_i) + " End Index: ", str(second_edge.end_i))
    #print("Substring: ", txt[second_edge.start_i: second_edge.end_i + 1])

    #root.children[txt[2]] = third_edge
    #print("Children of root: ", root.children.keys())
    #print("Edge 2, Start Index: ", str(third_edge.start_i) + " End Index: ", str(third_edge.end_i))
    #print("Substring: ", txt[third_edge.start_i: third_edge.end_i + 1])

    # Turn manual ^ into automatic using loop 
    for i in range(0, len(txt)):
        curr_node = root 
        curr_pos = i # Where to insert
        
        while curr_pos < len(txt):
            if txt[curr_pos] not in curr_node.children:
                edge = Edge(curr_pos, len(txt) - 1, Node())
                curr_node.children[txt[curr_pos]] = edge 

                print("Edge: ", curr_pos, "Start and End Index: ", curr_pos, " ", len(txt) - 1, " Substring: ", txt[edge.start_i: edge.end_i + 1])
                break
            else:
                existing_edge = curr_node.children[txt[curr_pos]]
                existing_start = existing_edge.start_i
                existing_end = existing_edge.end_i
                existing_child = existing_edge.child
                match_len = 0 

                print("Conflict at suffix:", curr_pos)
                print("Existing edge:", txt[existing_edge.start_i: existing_edge.end_i + 1])
                print("New suffix:", txt[curr_pos:])
                while existing_start <= existing_end and curr_pos < len(txt) and txt[existing_start] == txt[curr_pos]:
                    match_len += 1
                    curr_pos += 1
                    existing_start += 1

                if match_len == existing_edge.end_i - existing_edge.start_i + 1: # Checking for full match
                    if curr_pos == len(txt):
                        break
                    curr_node = existing_edge.child
                    continue

                last_match = existing_edge.start_i + match_len - 1 # Rule 2 alternate. Split at mismatch
                print("Match length:", match_len)
                print("Last matched index:", last_match)

            
                new_internal_node = Node()
                new_edge = Edge(curr_pos, len(txt) - 1, Node())
                old_edge = Edge(last_match + 1, existing_end, existing_child)

                existing_edge.end_i = last_match
                new_internal_node.children[txt[curr_pos]] = new_edge
                new_internal_node.children[txt[last_match + 1]] = old_edge
                existing_edge.child = new_internal_node 

                print("Internal children:", new_internal_node.children.keys())

                break