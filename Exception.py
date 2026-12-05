testcase="fail"
# if testcase == "fail":
#     # raise Exception("This is a test exception.")
#     pass
# assert testcase == "pass", ("Test case failed as expected.")
#try-catch block to handle the assertion error
# try:
#     assert testcase== "pass", ("Test case failed as expected.")
# except Exception as exc:
#     print(f"Caught an assertion error: {(exc).__class__.__name__}")
#     print(f"Error message: {exc}")

#Shopping cart 
ItemsInCart=0
def add_to_cart(items_to_add):
    global ItemsInCart
    if (items_to_add<0):
        raise Exception("Cannot add a negative number of items.")
    elif(ItemsInCart+items_to_add>5):
        raise Exception ("Cart limit exceeded.")
    ItemsInCart+=items_to_add
    print(f"{items_to_add} items added. Total in cart: {ItemsInCart}")
try:   
    add_to_cart(2)
    add_to_cart(-1)
    add_to_cart(3)
    add_to_cart(4)
except Exception as e:
    print(e)
    


