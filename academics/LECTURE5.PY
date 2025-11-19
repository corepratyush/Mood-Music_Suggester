#LOOPS
# LOOPS ARE USED TO REPEAT INSTRUCTIONS
# WHILE LOOPS
# FOR LOOPS



count = 1            #this count is called iterator and baar baar chakkar lgana is iteration
while count<=5 :     #jbtk condition true rhegi tbtk loop chlta rhega
    print("hello")
    count = count + 1 #or count += 1

print(count)







# print numbers from 1 to 5
i= 1
while i <=5:
     print(i)
     i+=1





#BREAK AND CONTINUE
# BREAK - USED TO TERMINATE THE LOOP WHEN ENCOUNTERED
# CONTINUE - TERMINATES THE EXECUTION IN THE CURRENT
# ITERATION AND CONTINUES EXECUTION OF THE
# LOOP WITH HE NEXT ITERATION


i = 1
while i <= 5:
     print(i)
     if( i == 3):
          break
     i = i + 1
print("end of loop") #desired numbber milne ke baad loop bnd ho jayega






i = 0
while i <= 5:
    if(i == 3):
        i+=1
        continue
    print(i)
    i+=1          #jo i ke equal h eg 3 wo ni milelga. instead loop continue hoga bina 3 ke



#print odd numbers upto 10
i = 0
while i<= 10:
    if(i%2!=0):
        i+=1
        continue
        print("odd number")
    i+= 1
        




#FOR LOOPS

list = ["apple", "mango","grapes","cheeku"]
for el in list:          #el is a variable , we can take anything
    print(el)