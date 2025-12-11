import pickle
import os
import random
import mysql.connector as db
con=db.connect(host='localhost',user='root',passwd='password',database='air')
cur=con.cursor()
x={1:None,2:None,3:None,4:None,5:None,6:None,7:None,8:None,9:None,10:None,11:None,12:None,13:None,14:None,15:None,16:None,17:None,18:None,19:None,20:None,21:None,22:None,23:None,24:None,25:None,26:None,27:None,28:None,29:None,30:None,31:None,32:None,33:None,34:None,35:None,36:None,37:None,38:None,39:None,40:None}
admin=0
User_id=''


def seat_availability():     # To Check availabilty of seats in a flight
    try:
        id=input('Enter id of flight to check availability: ')
        print()
        f1=open(f"{id}.dat",'rb')
        x=pickle.load(f1)
        seats=0
        for i in x:
            if x[i]==None:
                seats=seats+1
        print('Number of seats available in flight',id,'= ',seats)
        print()
        f1.close()
    except:
        print('Incorrect flight id')
        print()
        seat_availability()


def cancel():     # To Cancel flight tickets 
    try:
        id=input('Enter id of flight to cancel tickets: ')
        print()
        num=int(input('Enter number of tickets to be cancelled: '))
        print()
        f1=open(f"{id}.dat",'rb')
        f2=open('temp.dat','wb')
        x=pickle.load(f1)
        found=0
        for i in x:
            if x[i]==User_id:
                x[i]=None
                found=found+1
            if found==num:
                break
        if found==0:
            print('Sorry, you have not booked this flight')
            print('Please enter correct id of the flight booked')
            print()
            f2.close()
            f1.close()
            os.remove('temp.dat')
            cancel()
        elif found<num:
            print('You have booked only',found,'tickets in this flight')
            print('Please enter correct number of tickets to be cancelled')
            print()
            f1.close()
            f2.close()
            os.remove('temp.dat')
            cancel()
        else:
            print('You have cancelled',found,'tickets')
            print()
            pickle.dump(x,f2)
            f1.close()
            f2.close()
            os.remove(f"{id}.dat")
            os.rename('temp.dat',f"{id}.dat")
    except:
        print('Incorrect flight id')
        os.remove('temp.dat')
        print()
        cancel()


def booking():      # For Booking flight tickets 
    try:
        id=input('Enter id of flight to book: ')
        f1=open(f"{id}.dat",'rb')
        f2=open('temp.dat','wb')
        num=int(input('Enter number of passengers: '))
        print()
        x=pickle.load(f1)
        booked=0
        seats=[]
        for i in x:
            if x[i]==None:
                x[i]=User_id
                booked=booked+1
                seats.append(i)
            if booked==num:
                break
        if booked<num:
            print('Sorry, only',booked,'seats are available')
            print('Please choose another flight')
            print()
            f1.close()
            f2.close()
            os.remove('temp.dat')
            booking()
        else:
            cur.execute(f" select * from flights where F_ID='{id}'")
            r=cur.fetchone()
            l=[]
            for i in range(1,num+1):
                name=input('Enter name of passenger: ')
                age=int(input('Enter age of passenger: '))
                print()
                t=(name,age)
                l.append(t)
            print("***************************************************")
            print("*                     RECEIPT                     *")
            print("*                Booking Confirmed                *")
            print("*                                                 *")
            for i in range(len(l)):
                print('*','Name:',l[i][0],'\t  Age:',l[i][1],'\t Seat no:',seats[i],'     *')
                print("*                                                 *")
            print("*                                                 *")
            print('* Destination:',r[3], "\tDept. time:",r[1],'*')    
            print("*                                                 *")
            print("* Price:",r[5],"x",num,'\t\tArr. time:',r[2],' *')
            print("*                                                 *")
            print("*              TOTAL PRICE :\u20B9",r[5]*num,'\t\t  *')
            print("***************************************************")
            print()
            pickle.dump(x,f2)
            f1.close()
            f2.close()
            os.remove(f"{id}.dat")
            os.rename('temp.dat',f"{id}.dat")
            print()
    except ValueError:
        print('Please enter an integer value')
        print()
        os.remove('temp.dat')
        booking()
    except FileNotFoundError:
        print()
        print('Incorrect flight id')
        print()
        booking()
    except:
        print('Incorrect flight id')
        print()
        os.remove('temp.dat')
        booking()


def display_all():      # Display the details of all flights 
    print(' F_id   Departure Arrival  Destination\t Status\t\tPrice   Seats')
    print()
    cur.execute('select * from flights')
    r=cur.fetchall()
    for i in r:
        f1=open(f"{i[0]}.dat",'rb')
        x=pickle.load(f1)
        seats=0
        for j in x:
            if x[j]==None:
                seats=seats+1
        f1.close()
        print(i[0],'\t',i[1],'   ',i[2],' ',i[3],'  \t',i[4],'\t',i[5],'\t',seats)
    print()
    print()


def deleteflight():     # For Deleting a particular flight from database
    id=input('Enter flight id (5 characters): ')
    print()
    cur.execute(f" select * from flights where F_ID='{id}'")
    r=cur.fetchall()
    if r==[]:
        print('Incorrect flight id')
        print()
        return
    elif r!=[]:
        verify=input('Do you want to delete flight (Y/N): ')
        print()
        if verify in 'Yy':
            cur.execute(f"delete from flights where F_id='{id}'")
            con.commit()
            os.remove(f"{id}.dat")
            print('The flight has been deleted')
            print()
        elif verify in 'Nn':
            return
        else:
            print('Incorrect choice')
            print()
            deleteflight()

  
def addflight():       # To Add a new flight to the database
    id=input('Enter flight id (5 characters): ')
    dept=input('Enter departure time (HH:MM): ')
    arrival=input('Enter arrival time (HH:MM): ')
    destination=input('Enter destination: ')
    price=int(input('Enter price: '))
    print()
    print('The flight has been added to database')
    print()
    cur.execute(f"insert into flights values('{id}','{dept}','{arrival}','{destination}','on time','{price}')")
    con.commit()
    f=open(f"{id}.dat",'wb')
    pickle.dump(x,f)
    f.close()


def display():       # Display the details of a particular flight
    try:
        id=input('Enter flight id: ')
        print()
        cur.execute(f" select * from flights where F_ID='{id}'")
        r=cur.fetchone()
        f1=open(f"{id}.dat",'rb')
        x=pickle.load(f1)
        seats=0
        for j in x:
            if x[j]==None:
                seats=seats+1
        f1.close()
        print('\t\t\tID              =  ',r[0])
        print('\t\t\tDeparture time  =  ',r[1])
        print('\t\t\tArrival time    =  ',r[2])
        print('\t\t\tDestination     =  ',r[3])
        print('\t\t\tStatus          =  ',r[4])
        print('\t\t\tPrice           =   \u20B9',r[5])
        print('\t\t\tSeats available =  ',seats)
        print()
    except:
        print('Incorrect flight id')
        print()
        display()
        

def statuscheck():    # To Change the status of a particular flight
    id=input('Enter flight id: ')
    print()
    cur.execute(f"select F_id from flights where F_id='{id}'")
    r=cur.fetchall()
    if r==[]:
        print('Incorrect flight id')
        print()
        return
    stat=input('Enter current status of flight(on time, delayed, cancelled): ')
    print()
    if stat=='on time':
        cur.execute(f"update flights set F_status='on time' where F_id='{id}'")
        con.commit()
        print('Status Updated')
        print()
    elif stat=='delayed':
        cur.execute(f"update flights set F_status='delayed' where F_id='{id}'")
        con.commit()
        print('Status Updated')
        print()
    elif stat=='cancelled':
        cur.execute(f"update flights set F_status='cancelled' where F_id='{id}'")
        con.commit()
        print('Status Updated')
        print()
    else:
        print('Incorrect Input')
        print()
        statuscheck()
    print()


def start(c1):    # Login interface
    if c1=='1':
        user=input('Enter username: ')
        pwd=input('Enter password: ')
        print()
        cur.execute(f"select * from users where username='{user}'")
        r=cur.fetchone()
        if r==None:
            print('Incorrect Credentials')
            print('Please try Again')
            print()
            main()
        for i in r:
            if r[1]==pwd:
                if r[2]=='y':
                    global admin
                    admin=1
                else:
                    admin=2
                cur.execute(f"select user_id from users where Username='{user}'")
                r=cur.fetchone()
                global User_id
                User_id=r[0]
                return True
        else:
            print('Incorrect Credentials')
            print('Please try Again')
            print()
            main()
    elif c1=='2':
        user=input('Enter new username: ')
        cur.execute(f"select * from users where username='{user}'")
        print()
        r=cur.fetchall()
        if r==[]:
            pwd=input('Enter password: ')
            print()
            cur.execute('select user_id from users')
            userid=cur.fetchall()
            while(1):
                x=random.randrange(1000,9999)
                for i in userid:
                    if i[0]==x:
                        break
                else:
                    break
            cur.execute(f"insert into users values('{user}','{pwd}','n','{x}')")
            con.commit()
            User_id=x
            admin=2
            print('New account has been created')
            print()
        else:
            print('User already exists')
            print()
            print('Please enter another Username')
            main()
        return True
    else:
        print('Incorrect Input')
        main()


def clear():
    for i in range(100):
        print('\n')


def main():
    print()
    print('\t   -------- Welcome To Flight Management system --------')
    print()
    print()
    print("\t\t\t* * * * * * * * * * * * * * *")
    print("\t\t\t*  1.      Sign in          *")
    print("\t\t\t*  2.  Sign up as new user  *")
    print("\t\t\t* * * * * * * * * * * * * * *")
    print()
    c1=input("Enter choice (1,2): ")
    print()
    start(c1)

    
main()
#clear()
if admin==1:
    print('\t\t\t\tWelcome Admin')
    while(1):
        print('\t\t\t* * * * * * * * * * * * * * * *')
        print('\t\t\t*  1.  View flight details    *')
        print('\t\t\t*  2.  Update flight status   *')
        print('\t\t\t*  3.     Add new flight      *')
        print('\t\t\t*  4. Delete existing flight  *')
        print('\t\t\t*  5. Check seat availability *')
        print('\t\t\t*  6.        Logout           *')
        print('\t\t\t* * * * * * * * * * * * * * * *')
        print()
        c2=int(input('Enter choice (1,2,3,4,5,6): '))
        print()
        if c2==1:
            print('\t\t  * * * * * * * * * * * * * * * * * *')
            print('\t\t  *  1. View details by flight id   *')
            print('\t\t  *  2.  View all flight details    *')
            print('\t\t  * * * * * * * * * * * * * * * * * *')
            print()
            c4=int(input('Enter choice (1,2): '))
            print()
            if c4==1:
                display()
            elif c4==2:
                display_all()
            else:
                print('Incorrect input')
                print()
        elif c2==2:
            statuscheck()
        elif c2==3:
            addflight()
        elif c2==4:
            deleteflight()
        elif c2==5:
            seat_availability()
        elif c2==6:
            print('\t\t\t  * * * * * * * * * *')
            print('\t\t\t  *  Thank you !!!  *')
            print('\t\t\t  * * * * * * * * * *')
            break
        else:
            print('Incorrect Input')
            print()
elif admin==2:
    print('\t\t\t\t  Welcome User')
    while(1):
        print('\t\t\t * * * * * * * * * * * * * * *')
        print('\t\t\t *  1.  View flight details  *')
        print('\t\t\t *  2.  Book flight tickets  *')
        print('\t\t\t *  3. Cancel flight tickets *')
        print('\t\t\t *  4.        Logout         *')
        print('\t\t\t * * * * * * * * * * * * * * *')
        print()
        c3=int(input('Enter choice (1,2,3,4): '))
        print()
        if c3==1:
            print('\t\t  * * * * * * * * * * * * * * * * * *')
            print('\t\t  *  1. View details by flight id   *')
            print('\t\t  *  2.  View all flight details    *')
            print('\t\t  * * * * * * * * * * * * * * * * * *')
            print()
            c5=int(input('Enter choice (1,2): '))
            print()
            if c5==1:
                display()
            elif c5==2:
                display_all()
            else:
                print('Incorrect input')
                print()
        elif c3==2:
            display_all()
            booking()
        elif c3==3:
            display_all()
            cancel()
        elif c3==4:
            print('\t\t\t  * * * * * * * * * *')
            print('\t\t\t  *  Thank you !!!  *')
            print('\t\t\t  * * * * * * * * * *')
            break
        else:
            print('Incorrect Input')
cur.close()
con.close()

