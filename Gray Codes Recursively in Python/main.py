def get_gray_codes(n):
    if n == 0:
        return ['']
    first_half = get_gray_codes(n - 1)
    second_half = first_half.copy()
 
    first_half = ['0' + code for code in first_half]
    second_half = ['1' + code for code in reversed(second_half)]
 
    return first_half + second_half
 
while True:
    print("\n============== Swap the First and Last Characters of a String ==============\n") 

    n = int(input('Enter the number of bits: '))
    codes = get_gray_codes(n)
    print('All {}-bit Gray Codes:'.format(n))
    print(codes)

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
