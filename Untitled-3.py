mov1=input("first movie name:")
mov2=input("second movie name:")
mov3=input("third movie name:")
movies=[]
movies.append(mov1)
movies.append(mov2)
movies.append(mov3)
print(movies)
list1=[1,2,3,5]
list2=[1,3,3,1]
copylist1=list1.copy()
copylist1.reverse()
if(copylist1==copylist1.reverse):
    print("list is palindrome")
else:
    print("list is not palindrome")
print(list2.count(1))
list2.sort()
print(list2)