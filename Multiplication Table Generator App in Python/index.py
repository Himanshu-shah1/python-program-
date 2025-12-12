print("\n\n============== Multiplication Table Generator App==============\n\n")

while True:
   restart=False

   num = int(input("Enter a number: "))

   for i in range(1, 11):
      print(num, 'x', i, '=', num*i)

   user_input=input("\n\nYou want to try again? (Yes/No):")
   print("\n\n")
   if user_input.lower()=='no':
      print("Exiting App....")
      break

   elif user_input.lower()=='yes':
      restart=True

   else:
      print("Wrong input.")
      restart=True

   if restart:
      continue
