def send_to_human(complaint, reason):
    with open("human_tickets.txt", "a", encoding="utf-8") as file:
        file.write(f"Complaint: {complaint} | Reason: {reason}\n")
    print("HELPER:- I've passed this to our team. They will contact you.")

    
text1=input("Enter your Query :").lower()
Risky=["Fraud","Legal","Police","Hacked"]
found=False

for word in Risky:
    if word in text1:
        found=True
if found:
    send_to_human(text1,"Risky word")
            
elif "refund" in text1:
    print("HELPER:-May i know the reason behind it")
    text1_1=input("You Said :").lower()
    if "didn't get my order" in text1_1:
        print("HELPER:-Sorry for the inconvinience.Please be patient let me check wheather payment was recieved or not")
        print("HELPER:- Payment was received.Would you like to receive the order or continue with refund ?")
        text1_2=input("You said :").lower()
        if "receive the order" in text1_2:
            print("HELPER :- THANK YOU . We are procesing your order as we are speaking ....")
        else:
            print("HELPER:- THANK YOU . We will be refunding your money within 48 hrs")
    if "damaged" in text1_1:
        print("HELPER:- Would you like to return and receive a new product or continue with refund")
        text1_3=input("You said:").lower()
        if "return" in text1_3:
            print("THANK YOU.We will pick the damaged one andgive you a new one ")
        elif "refund" in text1_3:
            print("THANK YOU.Your refund is under process")
        else:
            send_to_human(text1_1,text1_3)    
    if "wrong" in text1_1:
        print("HELPER:- Sorry for the inconvinience.")
        print("HELPER:- Despite that we would like to confirm that you recieved a wrong order Can you send a picture of product you recieved")
        print("HELPER:- Would you like to return and receive a new product or continue with refund")
        text1_4=input("You said:").lower()
        if "return" in text1_4:
            print("THANK YOU.We will pick the wrong one and give you a new one ")
        elif "refund" in text1_4:
            print("THANK YOU.Your refund is under process and it will be processed within 48 hrs")
        else:
            send_to_human(text1_1,text1_4)
    if "Payment failed" in text1_1:
        print("HELPER:- Sorry for the inconvinience.Please be patient let me check wheather payment was recieved or not")
        print("HELPER:- Payment was not received. Would you like to try again or continue with refund ?")
        text1_5=input("You said :").lower()
        if "try again" in text1_5:
            print("HELPER :- THANK YOU . We are processing your order as we are speaking ....")
        elif "refund" in text1_5:
            print("HELPER:- THANK YOU . We will be refunding your money within 48 hrs")
        else:
            send_to_human(text1_1,text1_5)


elif "delivery" in text1:
    print("HELPER:- What is your query related to delivery..")
    text2_1=input("You said: ").lower()
    if "late" in text2_1:
        print("HELPER:-SORRY FOR THE ISSUE \n Can you please share your Order Id")
        text2_2=input("Your Order Id is :").lower()
        print("HELPER:-We are traking your order for Order Id",text2_2)
        print("HELPER:-Order tracking successful, You will recieve your order sortly") 
    
    if "address" in text2_1:
        print("HELPER:-Can you please share your Order Id")
        text2_3=input("Your Order Id is :").lower()
        print("HELPER:-The Order has already been under shipping process to your previous address")
        print("HELPER:-Would you like to change the Shipping Address for your Order Id",text2_3)
        text2_4=input("You said : ").lower()
        if "yes" in text2_4:
            print("THANK YOU YOUR ORDER WILL BE SHIPPED TO YOUR NEW ADDRESS\n Please give your new address details")
            text2_5=input("Your New Address is : ").lower()
            print("Your Order will be shipped to new address that is:",text2_5)
        elif "no" in text2_4:
            print("THANK YOU \n Your order will be shipped to your previous address")
        else:
            send_to_human(text2_1,text2_4)
    if "track" in text2_1:
        print("HELPER :- PLEASE Share Your Order Id with us ")
        text2_6=input("Order Id :- ").lower()
        print("Your Order is currently under Shipping process and it will reach to you on time\n THANK YOU ")  


elif "login" in text1:
    print("HELPER:- What problem are you facing regaring LOGIN ")
    text3_1=input("You Said :- ").lower()
    if "password" in text3_1:
        print("HELPER :-Would you like to change your previous password..")
        text3_2=input("you said :").lower()
        if "yes" in text3_2:
            print("HELPER :- PLEASE TYPE THE E-mail Id THROUGH WHICH YOU LOGGED IN ")
            text3_3=input("You said : ").lower()
            print("HELPER:- A reset link has been sent . Use it to set a new password.")
            print("HELPER :-PASSWORD HAS BEEN UPDATED\n Try to Login Now ")
        elif "no" in text3_2:
            print("HELPER :- TRY PUTTING THE PASSWORD AGAIN ")
    elif "hacked" in text3_1:
        print("HELPER:- SORRY TO HEAR THAT\n We will try our best to recover it ")
        send_to_human(text3_1,"query")
    elif "otp" in text3_1:
        print("SORRY TO HEAR THAT \n Please verify the Phone Number")
        print("\n If after typing the correct number you are receing the wrong Otp please send us your E-mail Id")
        text3_4=input("You said:-").lower()
        print("A verification link has been sent after veryifying Otp will be sent to your Email Id")
        print("THANK YOU ......")
else:
    send_to_human(text1,"query")  
