def has_path(graph, src, dst):
  if src == dst:
    return True

  for neighbour in graph[src]:
    result = has_path(graph, neighbour, dst)
    if result == True:
      return True

  return False

