def undirected_path(edges, node_A, node_B):
  graph = {}
  for edge in edges:
    if edge[0] not in graph and edge[1] not in graph:
      graph[edge[0]] = [edge[1]]
      graph[edge[1]] = [edge[0]]
    elif edge[0] not in graph and edge[1] in graph:
      graph[edge[0]] = [edge[1]]
      graph[edge[1]].append(edge[0])
    elif edge[1] not in graph and edge[0] in graph:
      graph[edge[1]] = [edge[0]]
      graph[edge[0]].append(edge[1])
    elif edge[0] in graph and edge[1] in graph:
      graph[edge[1]].append(edge[0])
      graph[edge[0]].append(edge[1])
      
  visited = set([node_A])
  
  def dfs(graph, src, dst):
    if src == dst:
      return True
 
    for neighbour in graph[src]:
      if neighbour not in visited:
        visited.add(neighbour)
        result = dfs(graph, neighbour, dst)
        if result == True:
          return True

    return False

  return dfs(graph, node_A, node_B)

