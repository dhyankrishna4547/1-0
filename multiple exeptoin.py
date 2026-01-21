try:
     num1,num2=eval(input("enter two numbers ,separated by a comma:"))
     result=num1/num2
     print ("result is",result)
except ZeroDivisionError:
     print("Division by zero is error !!")
except SyntaxError:
     print("Comma is missing .enter number separted by comma like this 1,2")
except :
     print("Wrong input")
else: 
     print("No exception")
finally: 
     print("This will execte on matter what")         