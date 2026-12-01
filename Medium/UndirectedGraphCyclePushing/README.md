<h2><a href="#">Undirected Graph CyclePushing...</a></h2>
<h3>Difficulty: Medium</h3><hr>
<p dir="ltr"><span style="font-size: 14pt;">Given an undirected graph with <strong><strong>V</strong></strong> vertices numbered from <strong><strong>0</strong></strong> to <strong><strong>V - 1</strong></strong>, represented by an adjacency list <strong><strong>adj[][]</strong></strong>, where adj[u] contains all vertices adjacent to vertex u, find if the graph contains a cycle.</span></p><p dir="ltr"><span style="font-size: 14pt;">Return true if the graph contains a cycle; otherwise, return false.</span></p><p dir="ltr"><span style="font-size: 14pt;"><strong><strong>Note:</strong></strong> The graph may consist of multiple connected components.</span></p><p><span style="font-size: 18px;"><strong>Examples:</strong></span></p><pre><span style="font-size: 18px;"><strong>Input: </strong>adj[][] = [[1, 2], [0, 2], [0, 1, 3], [2]]
<strong>Output: </strong>true
<strong>Explanation:</strong> 
</span><img src="https://media.geeksforgeeks.org/img-practice/prod/addEditProblem/891735/Web/Other/blobid1_1743510240.jpg" width="176" height="158"><br><span style="font-size: 18px;">1 -&gt; 2 -&gt; 0 -&gt; 1 is a cycle.</span>
</pre><pre><span style="font-size: 18px;"><strong>Input: </strong></span><span style="font-size: 14pt;">adj[][] = [[1], [0, 2], [1, 3], [2]]</span>
<strong><span style="font-size: 18px;">Output: </span></strong><span style="font-size: 18px;">false</span><span style="font-size: 18px;">
<strong>Explanation: 
</strong></span><img src="https://media.geeksforgeeks.org/img-practice/prod/addEditProblem/891735/Web/Other/blobid2_1743510254.jpg" width="169" height="153"><br><span style="font-size: 18px;">No cycle in the graph.</span>
</pre>