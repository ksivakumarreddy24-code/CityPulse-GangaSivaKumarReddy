for i in range(1,30):
    print(i)

for i in range(1,20):
    if i == 4:
        continue
    if i == 18:
        break
    else:
        continue

fruits = ["mango,apple,guava,pineapple,papaya,grapes"]

for i in fruits:
    if i == "pineapple":
        print("yes") 
    else:
        print("No")

