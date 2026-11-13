while True :
    # user inputs
    user_input = input("Enter Your Number : ")

    if user_input == "exit" :
        print("exited")
        break

    # loop
    if int(user_input) < 2 :
        print("aval nist ...")
    else :
        for i in range(2,int(user_input)) :
            if int(user_input) % i == 0 :
                print("aval nist ...")
                break
        else : 
            print("aval hast ...")
    
        
        