while True:
    print("\n============== Print Pascal's Triangle ==============\n")

    n=int(input("Enter number of rows: "))
    a=[]
    for i in range(n):
        a.append([])
        a[i].append(1)
        for j in range(1,i):
            a[i].append(a[i-1][j-1]+a[i-1][j])
        if(n!=0):
            a[i].append(1)
    for i in range(n):
        print("   "*(n-i),end=" ",sep=" ")
        for j in range(0,i+1):
            print('{0:6}'.format(a[i][j]),end=" ",sep=" ")
        print()


    opt = input("\nDo you want to try again?(yes/no): ")
           
    if opt.lower() == 'yes':
        ret=False
    elif opt.lower() == 'no':
        ret=True
        print("Exiting program....")
    else:
        print("Please enter yes/no:")
        break
 
    if ret == False:
        continue
