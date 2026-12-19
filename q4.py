"""
    Write python program to input the required product quantity and available
    stock quantity.

    If the avaiable stock is greater than or equal to required quantity, display "Order Can Be Processed".
    Otherwise, display "Insufficient Stock".
"""

#product quantity, stock quantity

product_quantity = int(input("Enter Product Quantity: "))
stock_quantity = int(input("Enter Stock Quantity: "))


if (stock_quantity >= product_quantity):
    print("Order Can be Processed")
else:
    print("Insufficient Stock")



