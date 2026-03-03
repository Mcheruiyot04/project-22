
fruit_list = {'apples' : 2, 'oranges' : 2, 'bananas' : 2, 'lemons' : 4, 'pineapple' : 1}
  
print("The original fruit shopping list: " +  str(fruit_list))
  

K = 2

res = 0
for key in fruit_list:
    if fruit_list[key] == K:
        res = res + 1
      

print("Frequency of K is : " + str(res))