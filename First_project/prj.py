import random

print("\n")
print("="*80)
print("             🚗 SMART RENTAL VEHICLE MANAGEMENT SYSTEM 🚗")
print("="*80)
print("           Safe • Fast • Reliable • Affordable Rental Service")
print("="*80)
book_state=0
password=None
username=None
location=None
age=None
name=None
city=None
mobile_no=None
tvs=0
plusar=0
yamah=0
activa=0
jupiter=0
destiny=0
maruti=0
ertica=0
innova=0
vehicle=None
damage=None
vehicle_add=None
price_add=None
update_vehicle=None
update_price=None
while True:
    print("main menu")
    print("1.\t customer panel")
    print("2.\t Admin panel")
    print("3.\t company Information")
    print("4.\t help & support")
    print("5 \t feedback & complain")
    print("6.\t Exit")
    
    choice=int(input("ENTER YOUR CHOICE:="))
    match choice:
        case 1:
            while True:
                print("1. \t to login process")
                print("2. \t to back to main menu")
                choice=int(input("Login press 1 ::   "))
                match choice:
                    case 1:
                        userName=input("Enter the user name :")
                        passWord=input("Enter the pass word ")
                        x=0
                        if username==userName and passWord==password:
                            x=1
                            print("Valid User")
                            while True:
                                print("1.\t Rent vehicle")
                                print("2.\t booking status")
                                print("3.\t return vehicles")
                                print("4.\t total bill")
                                print("5.\t back")
                                choice=int(input("enter the choice"))
                                match choice:
                                    case 1:
                                        while True:
                                            print("1. bike")
                                            print("2. scooter")
                                            print("3. car")
                                            print("4.back")
                                            choice=int(input("enter the choice="))
                                            match choice:
                                                case 1:
                                                    while True:
                                                        print("TVS rider=4Rs/km \t  pulsar 150 =6Rs/km")
                                                        print("Yamaha R15=7Rs/km \t Toyal enfield Classic 350cc =8Rs/km")
                                                        print("Hero Xpluse 200=8RS/km")
                                                        vehicle=input("enter the bike name=").lower()
                                                        km=int(input("enter the km="))
                                                        if vehicle=="tvs rider":
                                                            price=km*4
                                                            print("the bike name =",vehicle)
                                                            print("the price =",price,"Rs")
                                                            tvs=1
                                                            book_state=1
                                                            break
                                                        elif vehicle=="pulsar":
                                                            price=km*6
                                                            print("the bike name =",vehicle)
                                                            print("the price =",price,"Rs")
                                                            pulsar=1
                                                            book_state=1
                                                            break
                                                        elif vehicle=="yamah":
                                                            price=km*6
                                                            print("the bike name =",vehicle)
                                                            print("the price =",price,"Rs")
                                                            yamah=1
                                                            book_state=1
                                                            break
                                                        else:
                                                            print("the bike in not in stock")
                                                            break
                                                case 2:
                                                    while True:
                                                        print("activa=3Rs/km  \t jupiter=4rs/km ")
                                                        print("access=3Rs/km  \t destiny=4rs/km ")
                                                        print("ola s1X=1Rs/km  \t TVS iqube=2rs/km ")
                                                        print("ather 450=3Rs/km \t ampere nexus=3rs/km ")
                                                        vehicle=input("enter the scooter name=")
                                                        km=int(input("ente the km"))
                                                        if vehicle=="activa":
                                                            price=km*3
                                                            print("the scooter name=",vehicle)
                                                            print("the price is =",price,"Rs")
                                                            activa=1
                                                            book_state=1
                                                            break
                                                        elif vehicle=="destiny":
                                                            price=km*4
                                                            print("the scooter name=",vehicle)
                                                            print("the price is =",price,"Rs")
                                                            destiny=1
                                                            book_state=1
                                                            break
                                                        elif vehicle=="jupiter":
                                                            price=km*4
                                                            print("the scooter name=",vehicle)
                                                            print("the price is =",price,"Rs")
                                                            jupiter=1
                                                            book_state=1
                                                            break
                                                        else:
                                                            print("the scooter is not in stock")
                                                            break
                                                case 3:
                                                    while True:
                                                        print("wagenor=18Rs/km  \t ertica=20rs/km ")
                                                        print("innova=25Rs/km  \t cruise=30rs/km ")
                                                        print("maruti=14Rs/km  \t nexon=15rs/km ")
                                                        print("windsor=16Rs/km  \t BMW i4=20rs/km ")
                                                        vehicle=input("enter the car name=")
                                                        km=int(input("enter the km="))
                                                        if vehicle=="maruti":
                                                            price=km*14
                                                            print("the name of car=",vehicle)
                                                            print("the rent is=",price,"Rs")
                                                            bike_name=vehicle
                                                            maruti=1
                                                            book_state=1
                                                            break
                                                        elif vehicle=="ertica":
                                                            price=km*16
                                                            print("the name of car=",vehicle)
                                                            print("the rent is=",price,"Rs")
                                                            ertica=1
                                                            book_state=1
                                                            break
                                                        elif vehicle=="innova":
                                                            price=km*18
                                                            print("the name of car=",vehicle)
                                                            print("the rent is=",price,"Rs")
                                                            innova=1
                                                            book_state=1
                                                            break
                                                        else:
                                                            print("the stock is not in stock")
                                                            break
                                                case 4:
                                                    break       


                                    case 2:
                                        if book_state==1:
                                            print(f"name={name} \t city={location}")
                                            print(f"mobile no={mobile_no} age={age}")

                                            if tvs==1:
                                                print(f"The ordered vehicle={vehicle}")  
                                                print(f"the rent price is={price}Rs") 
                                            elif yamah==1:
                                                print(f"The ordered vehicle={vehicle}")  
                                                print(f"the rent price is={price}Rs") 
                                            elif pulsar==1:
                                                print(f"The ordered vehicle={vehicle}")  
                                                print(f"the rent price is={price}Rs") 
                                            elif activa==1:
                                                print(f"The ordered vehicle={vehicle}")  
                                                print(f"the rent price is={price}Rs")  
                                            elif jupiter==1:
                                                print(f"The ordered vehicle={vehicle}")  
                                                print(f"the rent price is={price}Rs")  
                                            elif destiny==1:
                                                print(f"The ordered vehicle={vehicle}")  
                                                print(f"the rent price is={price}Rs")  
                                            elif maruti==1:
                                                print(f"The ordered vehicle={vehicle}")  
                                                print(f"the rent price is={price}Rs")  
                                            elif ertica==1:
                                                print(f"The ordered vehicle={vehicle}")  
                                                print(f"the rent price is={price}Rs")  
                                            elif innova==1:
                                                print(f"The ordered vehicle={vehicle}")  
                                                print(f"the rent price is={price}Rs")  
                                            
                                        else:
                                            print("****FRIST SELECT THE RENT*****")
                                            continue    
                                    case 3:
                                        if book_state==1:

                                            print("if the vehicle is HARMED or DAMGED mention  How much ....")
                                    
                                            damage=int(input("enter the % of damaged vehicle="))
                                            if damage<=10:
                                                print("10% fine will added actual vehicle price")
                                            elif damage>=10 and damage<=50:
                                                print("the 30% will be added actual vehicle price")
                                            elif damage>=51 and damage>=70:
                                                print("the 50% fine will  actual vehicle price ")
                                            else:
                                                print("80% fine will be added vehicle price")

                                        else:
                                            print("first SELECT  the rent menu")
                                            continue
                                    case 4:
                                        while True:
                                            if book_state==1:

                                                print("="*80)
                                                print("                     🎁 LUCKY DISCOUNT OFFER 🎁")
                                                print("="*80)
                                                print("✅ You Have Already Received A 10% Discount.")
                                                print()
                                                print("🎲 Want To Try Your Luck?")
                                                print("Choose A Lucky Discount Card For A Chance To Win")
                                                print("A Higher Or Lower Discount.")
                                                print()
                                                print("⚠ Note:")
                                                print("• Your Discount May Increase Above 10%")
                                                print("• Your Discount May Also Decrease Below 10%")
                                                print("• The Final Discount Depends On The Lucky Card You Select.")
                                                print()
                                                print("🍀 Choose Wisely... Best Of Luck!")
                                                print("="*80)

                                                if tvs==1:
                                                    print(vehicle)  
                                                    print(price)
                                                    print("1. getting the 10% discount")
                                                    print("2. getting the  DISCOUNT  according to card")
                                                    choice=int(input("enter the choice="))
                                                    match choice:
                                                        case 1:
                                                            total_bill=(price*10)/100
                                                            print(f"The Rented vehicle={vehicle}")
                                                            print(f"The Total bill calculated={total_bill}Rs ")
                                                            break
                                                        case 2:
                                                            card=random.randint(1,3)
                                                            if card==1:
                                                                print("the 5% discount= ")
                                                                total_bill=(price*5)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                            elif card==2:
                                                                print("the 12% discount= ")
                                                                total_bill=(price*12)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                            
                                                            elif card==3:
                                                                print("the 15% discount= ")
                                                                total_bill=(price*15)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break

                                                        
                                                elif yamah==1:
                                                    print(vehicle)  
                                                    print(price)  
                                                    print("1. getting the 10% discount")
                                                    print("2. getting the  discount according to card")
                                                    choice=int(input("enter the choice="))
                                                    match choice:
                                                        case 1:
                                                            total_bill=(price*10)/100
                                                            print(f"The Rented vehicle={vehicle}")
                                                            print(f"The Total bill calculated={total_bill}Rs ")
                                                            break
                                                        case 2:
                                                            card=random.randint(1,3)
                                                            if card==1:
                                                                print("the 5% discount= ")
                                                                total_bill=(price*5)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                            elif card==2:
                                                                print("the 12% discount= ")
                                                                total_bill=(price*12)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                            
                                                            elif card==3:
                                                                print("the 15% discount= ")
                                                                total_bill=(price*15)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break

                                                elif pulsar==1:
                                                    print(vehicle)  
                                                    print(price)  
                                                    print("1. getting the 10% discount")
                                                    print("2. getting the  discount according to card")
                                                    choice=int(input("enter the choice="))
                                                    match choice:
                                                        case 1:
                                                            total_bill=(price*10)/100
                                                            print(f"The Rented vehicle={vehicle}")
                                                            print(f"The Total bill calculated={total_bill}Rs ")
                                                            break
                                                        case 2:
                                                            card=random.randint(1,3)
                                                            if card==1:
                                                                print("the 5% discount= ")
                                                                total_bill=(price*5)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                            elif card==2:
                                                                print("the 12% discount= ")
                                                                total_bill=(price*12)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                            
                                                            elif card==3:
                                                                print("the 15% discount= ")
                                                                total_bill=(price*15)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break

                                                elif activa==1:
                                                    print(vehicle)  
                                                    print(price)  
                                                    print("1. getting the 10% discount")
                                                    print("2. getting the  discount according to card")
                                                    choice=int(input("enter the choice="))
                                                    match choice:
                                                        case 1:
                                                            total_bill=(price*10)/100
                                                            print(f"The Rented vehicle={vehicle}")
                                                            print(f"The Total bill calculated={total_bill}Rs ")
                                                            break
                                                        case 2:
                                                            card=random.randint(1,3)
                                                            if card==1:
                                                                print("the 5% discount= ")
                                                                total_bill=(price*5)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break   
                                                            elif card==2:
                                                                print("the 12% discount= ")
                                                                total_bill=(price*12)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                            
                                                            elif card==3:
                                                                print("the 15% discount= ")
                                                                total_bill=(price*15)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break


                                                elif jupiter==1:
                                                    print(vehicle)  
                                                    print(price)  
                                                    print("1. getting the 10% discount")
                                                    print("2. getting the  discount according to card")
                                                    choice=int(input("enter the choice="))
                                                    match choice:
                                                        case 1:
                                                            total_bill=(price*10)/100
                                                            print(f"The Rented vehicle={vehicle}")
                                                            print(f"The Total bill calculated={total_bill}Rs ")
                                                            break
                                                        case 2:
                                                            card=random.randint(1,3)
                                                            if card==1:
                                                                print("the 5% discount= ")
                                                                total_bill=(price*5)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                            elif card==2:
                                                                print("the 12% discount= ")
                                                                total_bill=(price*12)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                            
                                                            elif card==3:
                                                                print("the 15% discount= ")
                                                                total_bill=(price*15)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                elif destiny==1:
                                                    print(vehicle)  
                                                    print(price)  
                                                    print("1. getting the 10% discount")
                                                    print("2. getting the  discount according to card")
                                                    choice=int(input("enter the choice="))
                                                    match choice:
                                                        case 1:
                                                            total_bill=(price*10)/100
                                                            print(f"The Rented vehicle={vehicle}")
                                                            print(f"The Total bill calculated={total_bill}Rs ")
                                                            break
                                                        case 2:
                                                            card=random.randint(1,3)
                                                            if card==1:
                                                                print("the 5% discount= ")
                                                                total_bill=(price*5)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                            elif card==2:
                                                                print("the 12% discount= ")
                                                                total_bill=(price*12)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                            
                                                            elif card==3:
                                                                print("the 15% discount= ")
                                                                total_bill=(price*15)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break

                                                elif maruti==1:
                                                    print(vehicle)  
                                                    print(price)  
                                                    print("1. getting the 10% discount")
                                                    print("2. getting the  discount according to card")
                                                    choice=int(input("enter the choice="))
                                                    match choice:
                                                        case 1:
                                                            total_bill=(price*10)/100
                                                            print(f"The Rented vehicle={vehicle}")
                                                            print(f"The Total bill calculated={total_bill}Rs ")
                                                            break
                                                        case 2:
                                                            card=random.randint(1,3)
                                                            if card==1:
                                                                print("the 5% discount= ")
                                                                total_bill=(price*5)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                            elif card==2:
                                                                print("the 12% discount= ")
                                                                total_bill=(price*12)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                            
                                                            elif card==3:
                                                                print("the 15% discount= ")
                                                                total_bill=(price*15)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                elif ertica==1:
                                                    print(vehicle)  
                                                    print(price)  
                                                    print("1. getting the 10% discount")
                                                    print("2. getting the  discount according to card")
                                                    choice=int(input("enter the choice="))
                                                    match choice:
                                                        case 1:
                                                            total_bill=(price*10)/100
                                                            print(f"The Rented vehicle={vehicle}")
                                                            print(f"The Total bill calculated={total_bill}Rs ")
                                                            break
                                                        case 2:
                                                            card=random.randint(1,3)
                                                            if card==1:
                                                                print("the 5% discount= ")
                                                                total_bill=(price*5)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                            elif card==2:
                                                                print("the 12% discount= ")
                                                                total_bill=(price*12)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                            
                                                            elif card==3:
                                                                print("the 15% discount= ")
                                                                total_bill=(price*15)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                elif innova==1:
                                                    print(vehicle)  
                                                    print(price)
                                                    print("1. getting the 10% discount")
                                                    print("2. getting the  discount according to card")
                                                    choice=int(input("enter the choice="))
                                                    match choice:
                                                        case 1:
                                                            total_bill=(price*10)/100
                                                            print(f"The Rented vehicle={vehicle}")
                                                            print(f"The Total bill calculated={total_bill}Rs ")
                                                            break
                                                        case 2:
                                                            card=random.randint(1,3)
                                                            if card==1:
                                                                print("the 5% discount= ")
                                                                total_bill=(price*5)/100
                                                                print("the vehicle name =",vehicle)
                                                                print("the bill =",total_bill)
                                                                break
                                                            elif card==2:
                                                                print("the 12% discount= ")
                                                                total_bill=(price*12)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                                            
                                                            elif card==3:
                                                                print("the 15% discount= ")
                                                                total_bill=(price*15)/100
                                                                print(f"The Rented vehicle={vehicle}")
                                                                print(f"The Total bill calculated with card BENIFIT={total_bill}Rs")
                                                                break
                                            else:
                                                print("first veiw and selcet the rent menu")
                                                break
                                    case 5:
                                        break       
                                          


                        if x==0:
                            print("INvalid userName or Password ")
                            createUser=int(input("Cresate new profile pres 1 or exit press 2 "))    
                            match createUser:
                                case 1:
                                    username=input("Enter the user name : ")
                                    password=input("Enter the password ")
                                    name=input("enter your name=")
                                    location=input("enter the location")
                                    mobile_no=int(input("enter the moble no "))
                                    age=int(input("enter the age="))
                                case 2:
                                    break
                    case 2:
                        break
        case 2:
            while True:
                admin_name=input("enter the admin username=")
                admin_password=(input("enter the password="))
                if admin_name=="admin123" and admin_password=="1234":
                    vehicle_add=input("enter the vehicle to be added=",)
                    price_add=int(input("enter the new price to be add="))
                    update_vehicle=vehicle_add
                    update_price=price_add
                    print("="*18)
                    print(f"The update vehicle is ={update_vehicle} \n The  price={update_price}per km ")
                    print("="*18)
                    break
                else:  
                    print("invalid user password corrent")
                    break
        case 3:
            while True:
                print("1 \t know company info")
                print("2 \t back")
                choice=int(input("enter your choice="))
                match choice:
                    case 1:
                        print("\n")
                        print("="*74)
                        print("           🚗 SMART RENTAL VEHICLE MANAGEMENT SYSTEM 🚗")
                        print("="*74)

                        print("╔══════════════════════════════════════════════════════════════╗")
                        print("║                    COMPANY INFORMATION                      ║")
                        print("╠══════════════════════════════════════════════════════════════╣")
                        print("║ 🏢 Company : Smart Ride Rentals Pvt. Ltd.                   ║")
                        print("║ 📅 Established : 2025                                       ║")
                        print("║ 📍 Location : Indore, Madhya Pradesh                        ║")
                        print("║ 🚘 Services : Bike • Car • Scooty Rental                    ║")
                        print("║ ⭐ Features : Self Drive • Driver • Online Booking          ║")
                        print("║ 🎯 Mission : Safe, Fast & Affordable Travel                 ║")
                        print("║ 🌟 Vision  : Trusted Vehicle Rental Across India            ║")
                        print("║ 💙 Values  : Trust • Quality • Customer First               ║")
                        print("╠══════════════════════════════════════════════════════════════╣")
                        print("║        Thank You For Choosing Smart Ride Rentals!           ║")
                        print("║           Your Journey Begins With Us. 🚗                   ║")
                        print("╚══════════════════════════════════════════════════════════════╝")

                        print("="*74)
                    case 2:
                        break
        case 4:
            while True:
                print("1 help and support")
                print("2 back")
                choice=int(input("enter the choice="))
                match choice:
                    case 1:
                        print("\n")
                        print("="*76)
                        print("              🛠️ HELP & SUPPORT CENTER 🛠️")
                        print("="*76)

                        print("╔══════════════════════════════════════════════════════════════╗")
                        print("║                    HELP & SUPPORT                           ║")
                        print("╠══════════════════════════════════════════════════════════════╣")
                        print("║ 📞 Support Helpline : +91-9876543210                        ║")
                        print("║ 📧 Support Email    : support@smartride.com                 ║")
                        print("║ 🕒 Customer Support : 24 x 7 Available                      ║")
                        print("║ 🚗 Booking Support  : Always Ready To Assist                ║")
                        print("╠══════════════════════════════════════════════════════════════╣")
                        print("║ ✔ Keep Your Booking ID Safe                                ║")
                        print("║ ✔ Return Vehicle On Time                                   ║")
                        print("║ ✔ Report Any Damage Immediately                            ║")
                        print("║ ✔ Follow Company Rules & Safety Guidelines                 ║")
                        print("╠══════════════════════════════════════════════════════════════╣")
                        print("║      😊 We Are Always Happy To Help You! 😊               ║")
                        print("║         Thank You For Choosing Smart Ride! 🚗              ║")
                        print("╚══════════════════════════════════════════════════════════════╝")

                        print("="*76)
                    case 2:
                        break
        case 5:
            while True:
                print("1 feedback ")    
                print("2 complain")
                print("3 back")
                choice=int(input("enter the choice="))
                match choice:
                    case 1:
                        print("PLEASE SHARE YOUR FEEDBACK")
                        feedback=input("enter the feedback=",)
                        print(f"your feedback={feedback}")
                        print("="*70)
                        print("      ✅ FEEDBACK SUBMITTED SUCCESSFULLY")
                        print("="*70)
                        print("Thank You For Your Valuable Feedback!")
                        print("Your Suggestions Help Us Improve Our Services.")
                        print("We Hope To Serve You Again Soon. 😊")
                        print("="*70)
        
                    case 2:
                        name = input("👤 Enter Your Name        : ")
                        booking_id = input("🆔 Enter Booking ID      : ")
                        issue = input("⚠ Enter Your Complaint   : ")

                        print("\n" + "="*72)
                        print("                 📋 COMPLAINT REGISTRATION")
                        print("="*72)

                        print(f"👤 Customer Name : {name}")
                        print(f"🆔 Booking ID    : {booking_id}")
                        print(f"⚠ Complaint      : {issue}")

                        print("-"*72)
                        print("✅ Complaint Registered Successfully!")
                        print("🕒 Status          : Pending")
                        print("📞 Our Support Team Will Contact You Soon.")
                        print("⏳ Expected Resolution Time : Within 24 Hours")
                        print("-"*72)
                        print("🙏 Thank You For Your Patience.")
                        print("🚗 Smart Ride Rentals Is Always Happy To Help You!")
                        print("="*72)
                    case 3:
                        break
        case 6:
            break        
print("\n")
print("="*76)
print("                    🚗 THANK YOU FOR VISITING 🚗")
print("="*76)

print("╔══════════════════════════════════════════════════════════════╗")
print("║          Thank You For Using Our Rental System!             ║")
print("║                                                             ║")
print("║   😊 We Hope You Enjoyed Our Services.                      ║")
print("║   🚗 Have A Safe, Happy And Comfortable Journey.            ║")
print("║   💙 We Look Forward To Serving You Again.                  ║")
print("║                                                             ║")
print("║         ✨ Smart Ride Rentals Wishes You A Great Day! ✨     ║")
print("╚══════════════════════════════════════════════════════════════╝")

print("="*76)
print("               Program Closed Successfully...")
print("="*76)    