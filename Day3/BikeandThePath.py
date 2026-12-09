def findPath(maze,row,column,path):
  n=4
  if row<0 or column<0 or row>=n or column>=n:
        return False
  if maze[row][column]==0:
        return False
  if row==n-1 and column==n-1: #destination [3,3]
      print(path)
      return True
  maze[row][column]=0 #Check whether it is visited 
  #Going Down
  if findPath(maze,row+1,column,path+"D"):
      return True
  #Gping right
  if findPath(maze,row,column+1,path+"R"):
      return True
  maze[row][column]=1 #Set visited as 1
  return False
maze=[[1,0,0,0],
      [1,1,0,1],
      [0,1,0,0],
      [1,1,1,1]]

print(findPath(maze,0,0,""))