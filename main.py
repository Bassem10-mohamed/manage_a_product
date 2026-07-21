import time
import manage_a_products.manage_a_products as manage_a_products

print("hello, welcome to the store")
time.sleep(2)

while True:

  print("what would you like to do?")

  user_input = input("1. Add product\n2. View products\n3. Delete product\n4. Update product\n5. Exit\nEnter your choice: ")

  if user_input == "1":
    manage_a_products.get_all_products()
    print("these are all the products in the store")
    time.sleep(3)
    name = input("Enter product name: ")
    quantity = int(input("Enter stock quantity: "))
    price = float(input("Enter product price: "))
    manage_a_products.add_product(name, quantity, price)

  elif user_input == "2":
    manage_a_products.get_all_products()
    print("these are all the products in the store")
    time.sleep(3)

  elif user_input == "3":
    manage_a_products.get_all_products()
    print("these are all the products in the store")
    time.sleep(3)
    product_id_delete = input("Enter product id to delete: ")
    manage_a_products.delete_product(product_id_delete)

  elif user_input == "4":
    manage_a_products.get_all_products()
    print("these are all the products in the store")
    time.sleep(3)
    product_id_update = input("Enter product id to update: ")
    new_name = input("Enter new product name: ")
    new_quantity = int(input("Enter new stock quantity: "))
    new_price = float(input("Enter new product price: "))
    manage_a_products.update_product(product_id_update, new_name, new_quantity, new_price)

  elif user_input == "5":
    print("Exiting the program. Goodbye!")
    exit()

  else:
    print("Invalid choice. Please try again.")
