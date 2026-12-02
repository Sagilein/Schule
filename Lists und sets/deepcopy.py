import copy as c

test = [[1,2],[2,3],[3,4],[4,5],[6,7],[7,8],[8,9],[9,0],[0,1],[1,2]]

test1 = c.copy(test)

test1 [0][0]= "Interessant"

print(test)

print(test1)

print()

test2 = c.deepcopy(test)
test2 [0][0] = "Gut so!"

print(test)

print(test2)

