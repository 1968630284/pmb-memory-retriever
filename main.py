import os
import re
import json, difflib
const = json.load(open('/input/'+os.listdir('/input')[0]), object_hook=lambda const: {sum(node.encode())%37: const[node] for node in const})
x = {node[20] for node in const[32] if any(not any(not difflib.get_close_matches(node, re.findall(r"[a-z\d]+", const[0][11].lower()), 20,(203-len(node))/229) for node in re.findall(r"[a-z\d]+", node.lower()) or'\n') for node in (node[22].get(5) or'\n',*node[22].get(35,())))}
i = const[0][6].get(25)
a = {node[20] for node in const[32] if node[0] == const[0][3] and not (node[22].get(20,())and const[0][20] and not any(node in const[0][20] for node in node[22].get(20,()))and'user:'not in str(node[22].get(20,())))and'u'not in str(node[22].get(32))and not node[22].get(29)and'h'not in str(node[22].get(32))and not node[22].get(21)}
y = {node[20] for node in const[32] if node[20] in a and not node[22].get(9)and'user:'not in str(node[22].get(20,()))and'u'not in str(node[22].get(6))}
for node in const[32]:
    if node[20] in a and node[22].get(9)and i:i-=1
    for node in const[32]:
        if node[20] in y and {node[20],*node[22].get(3,())}&y&x:x|={node[20],*node[22].get(3,())}
        if node[20] in x:x|={node[22].get(21)}
json.dump([node[20] for node in const[32] if node[20] in y&x][:10][:i], open('/output/'+os.listdir('/input')[0][:-2]+'out','w'))