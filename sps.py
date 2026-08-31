d_t=("draw ! please try again \n")
u=0
c=0
while True:
    user=input("STON:--1\nPAPER:--2\nSIZER:--3\nscore :--4\nEXIT:--0=>")
    import random
    option=("STON","PAPER","SIZER")
    com=random.choice(option)
    print("com choos is=\t",com,"\n")
    if user=="1"and com=="PAPER":
        c+=1
        print("\tcom is won\n\tscore is =",c,"\n")
    elif user=="2"and com=="SIZER":
        c+=1
        print("\tcom is won\n\t score is=",c,"\n")
    elif user=="3"and com=="STON":
        c+=1
        print("\tcom is won\n\tscore is=",c,"\n")
    elif user=="1"and com=="SIZER":
        u+=1
        print("\tyou are won\n\tyou score is =",u,"\n")
    elif user=="2"and com=="STON":
        u+=1
        print("\tyou are won\n\tyou score is=",u,"\n")
    elif user=="3"and com=="PAPER":
        u+=1
        print("\tyou are won\n\tyou score is=",u,"\n")
    elif user=="0":
        print("done ! game is complited") 
        break 
    elif user=="4":
     print("user score is=",u)  
     print("computer score is =",c)
     if u<c:
         print("com is win\n")
     elif  u==0 and c==0:
             print("\npehele khelo to sahi\n")
     elif u==c:
         print("equal please ! one play again\n")        
     else:
             print("user is win \n congress\n")         
             
     
    elif user=="1"and com=="STON":
        print(d_t)
    elif user=="2"and com=="PAPER":
        print(d_t)
    elif user=="3"and com=="SIZER":
        print(d_t)  
    else:
        print("only choos 1,2,3,0")              