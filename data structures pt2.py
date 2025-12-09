my_tuple=("Anshika",9,2025)
print(my_tuple)

print(my_tuple)

my_tuple = ()
print(my_tuple)

my_tuple = (1,2,3)
print(my_tuple)

my_tuple = (1,"hello",3.4)
print(my_tuple)

my_tuple = ('p','e','r','m','i','t')
print(my_tuple[3])
print(my_tuple[0])

print("Sliced :", my_tuple[1:3])
for letter in (my_tuple):
    print("Hello",letter)

my_set = {1,2,2,3,4,4}
print("Set : ",my_set)

my_set.add(5)
print("Updated Set : ",my_set)

set1=my_set
set2={2,4,4,6}


likes_A={"cricket","football","travel","music"}
likes_B={"cricket","coding","movies","music"}

#union- all pages liked by A and B
all_likes=likes_A.union(likes_B)
print("All likes",all_likes)

# intersection-common likes
common_likes=likes_A.intersection(likes_B)
print("Common likes ",common_likes)

only_A=likes_A.difference(likes_B)
print("Difference likes ",only_A)

setc1 = {"green","blue"}
setc2 = {"grey","blue"}
print("Orginal sets :")
print(setc1)
print(setc2)
setc = setc1.intersection(setc2)
print("\nIntersection of above sets :")
print(setc)

setc = setc1.union(setc2)
print("\nUnion of above sets :")
print(setc)



