print("\t\t\t\t===================================")
print("\t\t\t\tTHE SAMRT RENTAL MANAGMENT SYSTEM")
print("\t\t\t\t===================================")
book_state=0
password=""
tvs=0
plusar=0
yamah=0
activa=0
jupiter=0
destiny=0
maruti=0
ertica=0
innova=0

while True:
    print("   main menu")
    print("1.\t customer panel")
    print("2.\t Admin panel")
    print("3.\t company Information")
    print("4.\t help & support")
    print("5.\t Exit")
    
    choice=int(input("ENTER YOUR CHOICE:="))
    match choice:
        case 1:
            
            while True:
                print("1.\t view vehicles")
                print("2.\t Rent vehicle")
                print("3.\t coustomer profile")
                print("4.\t booking status")
                print("5.\t return vehicles")
                print("6.\t back")

                choice=int(input("enter the choice="))
                match choice:
                    case 1:
                        while True:
                            print("1.\t Bike")
                            print("2.\t SCOOTER")
                            print("3.\t CAR")
                            print("4.\t back")
                            choice=int(input("enter the choice="))
                            match choice:
                                case 1:
                                    while True:
                                        print("1 petrol bike")
                                        print("2.electic bike")

                                        choice=int(input("enter the choice="))
                                        match choice:
                                            case 1:
                                                print("TVS rider=4Rs/km \t  pulsar 150 =5Rs/km")
                                                print("Yamaha R15=7Rs/km \t Toyal enfield Classic 350cc =8Rs/km")
                                                print("Hero Xpluse 200=8RS/km")
                                            case 2:
                                                print("Revolt Rv400=3Rs/km  \t oben Rorr=4rs/km ")
                                                print("ola roadsterX=3Rs/km  \t ultraviolette=4rs/km ")
                                        option=input("do you want to continue yes/no=").lower()
                                        if option == "yes":
                                            continue
                                        else:
                                            break
                                case 2:
                                    while True:
                                        print(")1 petrol scooter")
                                        print("2.electic scooter")
                                        choice=int(input("enter your choice="))

                                        match choice:
                                            case 1:
                                                print("activa=3Rs/km  \t jupiter=4rs/km ")
                                                print("access=3Rs/km  \t destiny=4rs/km ")
                                            case 2:
                                                print("ola s1X=1Rs/km  \t TVS iqube=2rs/km ")
                                                print("ather 450=3Rs/km  \t ampere nexus=3rs/km ")
                                        choice=input("do you want to continue yes/no ")
                                        if choice=="yes":
                                            continue
                                        else:
                                            break
                                case 3:
                                    while True:
                                        print(")1 petrol car")
                                        print("2.electic car")
                                        choice=int(input("enter the choice="))
                                        match choice:
                                            case 1:
                                                print("wagenor=18Rs/km  \t ertica=20rs/km ")
                                                print("innova=25Rs/km  \t cruise=30rs/km ")
                                            case 2:
                                                print("tiago=14Rs/km  \t nexon=15rs/km ")
                                                print("windsor=16Rs/km  \t BMW i4=20rs/km ")
                                        choice=input("do you wnat to continue yes/no").lower()       
                                        if choice=="yes":
                                            continue
                                        else:
                                            break
                                case 4:
                                    
                                    break
                    case 2:
                        while True:
                            print("1.bike")
                            print("2.scooter")
                            print("3.car")     
                            choice=int(input("enter the choice"))
                            match choice:
                                    case 1:
                                        bike_name=input("enter the name of bike").lower()
                                        km=int(input("enter the km="))
                                        if bike_name=="tvs rider":
                                            price=6*km
                                            print("the price=",price)
                                            book_state+=1
                                            tvs+=1
                                        elif bike_name=="plusar 150":
                                            price=7*km
                                            print("the price=",price)
                                            book_state+=1 
                                            plusar+=1
                                        elif bike_name=="Yamaha R15 ":
                                            price=10*km
                                            print("the price=",price)
                                            book_state+=1
                                            yamah+=1
                                        else:
                                            print("the vehicle not found")
                                            break
                                    case 2:
                                        scooter_name=input("enter the name of scooter").lower()
                                        km=int(input("enter the km="))
                                        if scooter_name=="activa":
                                            price=5*km
                                            print("the price=",price)
                                            book_state+=1
                                            activa+=1
                                        elif scooter_name=="jupiter":
                                            price=6*km
                                            print("the price=",price)
                                            book_state+=1
                                            jupiter+=1
                                        elif scooter_name=="destiny":
                                            price=7*km
                                            print("the price=",price)
                                            book_state+=1
                                            destiny+=1
                                        else:
                                            print("the vehicle not found")
                                            break
                                       
                                    case 3:
                                        car_name=input("enter the name of car").lower()
                                        km=int(input("enter the km="))
                                        if car_name=="maruti":
                                            price=11*km
                                            print("the price=",price)
                                            book_state+=1
                                            maruti+=1
                                        elif car_name=="ertica":
                                            price=13*km
                                            print("the price=",price)
                                            book_state+=1
                                            ertica+=1
                                        elif car_name=="innova":
                                            price=16*km
                                            print("the price=",price)
                                            book_state+=1
                                            innova+=1
                                        else:
                                            print("the vehicle not found")
                                            break
                        else:
                            print("please enter the password equal or above to 5 digit")
                            break

                    case 3:
                        name=input("enter the name=")
                        birth=int(input("enter the date of birth"))
                        mobile=int(input("enter the mobile no "))
                        location=input("enter the location")
                        username=input("enter the username")
                        password=int(input("enter the password"))         

                        print(f"name={name} , date-of-birth={birth}   ")
                        print(f"mobile no ={mobile} , location={location}   ")
                    
                    case 4:
                        if book_state>0:
                            print(f"name={name} , date-of-birth={birth}   ")
                            print(f"mobile no ={mobile} , location={location}   ")
                            if tvs>0:
                                print("the bike name=",bike_name)
                                print("the price is=",price)
                            elif plusar>0:
                                print("the bike name=",bike_name)
                                print("the price is=",price)
                            elif yamah>0:
                                print("the bike name=",bike_name)
                                print("the price is=",price)
                            elif activa>0:
                                print("the scooter  name=",scooter_name)
                                print("the price is=",price)
                            elif jupiter>0:
                                print("the scooter name=",scooter_name)
                                print("the price is=",price)
                            elif destiny>0:
                                print("the scooter name=",scooter_name)
                                print("the price is=",price)
                            elif maruti>0:
                                print("the car name=",car_name)
                                print("the price is =",price)
                            elif ertica>0:
                                print("the car name=",car_name)
                                print("the price is =",price)
                            elif innova>0:
                                print("the car name=",car_name)
                                print("the price is =",price)