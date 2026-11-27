#Loops allows you to repeat a block of code multiple times.
#There are two main types of loops in Python: 
# for loops.(range() function is used to generate a sequence of numbers, which can be used to control the number of iterations in a for loop.)
# while loops.(Repeatedly executes a block of code as long as a specified condition is true.)
for i in range(2):
    print("Hello, World!")
#for let's the machine know how many times to repeat the code block. In this case, it will print "Hello, World!" two times.
count = 0
while count <= 100:
    print(count)
    count += 10
    import random  # imported the module
    #