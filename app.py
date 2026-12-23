def send_to_human(complaint, reason):
    with open("human_tickets.txt", "a", encoding="utf-8") as file:
        file.write(f"Complaint: {complaint} | Reason: {reason}\n")
    print("HELPER:- I've passed this to our team. They will contact you.")



text1=input("Enter your Query :")
if "refund" in text1:
    print("HELPER:-May i know the reason behind it")
    text1_1=input("You Said :")
    if "didn't get my order" in text1_1:
        print("HELPER:-Sorry for the inconvinience.Please be patient let me check wheather payment was recieved or not")
        print("HELPER:- Payment was received.Would you like to receive the order or continue with refund ?")
        text1_2=input("You said :")
        if "receive the order" in text1_2:
            print("HELPER :- THANK YOU . We are procesing your order as we are speaking ....")
        else:
            print("HELPER:- THANK YOU . We will be refunding your money within 48 hrs")
    if "damaged" in text1_1:
        print("HELPER:- Would you like to return and receive a new product or continue with refund")
        text1_3=input("You said:")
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
        text1_4=input("You said:")
        if "return" in text1_4:
            print("THANK YOU.We will pick the wrong one and give you a new one ")
        elif "refund" in text1_4:
            print("THANK YOU.Your refund is under process and it will be processed within 48 hrs")
        else:
            send_to_human(text1_1,text1_4)
    if "Payment failed" in text1_1:
        print("HELPER:- Sorry for the inconvinience.Please be patient let me check wheather payment was recieved or not")
        print("HELPER:- Payment was not received. Would you like to try again or continue with refund ?")
        text1_5=input("You said :")
        if "try again" in text1_5:
            print("HELPER :- THANK YOU . We are processing your order as we are speaking ....")
        elif "refund" in text1_5:
            print("HELPER:- THANK YOU . We will be refunding your money within 48 hrs")
        else:
            send_to_human(text1_1,text1_5)

