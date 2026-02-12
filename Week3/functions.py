# def myFunction(a, b):  # Write a Function
#    sum = a +  b
#    print("The sum is:", sum)

# myFunction(1, 8)  # Call the Function

# Program to calculate the final price after a discount

def calculate_discount(price,discount_percent):
    if discount_percent >= 20:
        return price - (price * discount_percent / 100)
    else:
        return price
   
price = float(input("Enter original price:",))
discount_percent = float(input("Enter discount percentage:",))

final_price = calculate_discount(price,discount_percent)
print("Final price:", final_price)
