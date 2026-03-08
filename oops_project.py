class  chatbook:
    def __init__(self):
        self.user_name = ''
        self.password = ''
        self.loggedin = False
        self.menu()

    def menu(self):
        user_input = input("""Welcome to chatbook!! How would you like to proceed???
        1. press 1 to signup
        2. press 2 to signin 
        3. press 3 to write a post 
        4. press 4 to msg a friend 
        5. press any other key to EXIT""")  

        if user_input == "1":
            self.signup()
        elif user_input == "2":
            self.signin()
        elif user_input=="3":
            self.my_post()
        elif user_input=="4":
            self.sendmsg()
        else:
            exit()
   

    def signup(self):
        email = input("Enter email; here: ")
        pwd = input("Enter the password: ")
        self.user_name = email
        self.password = pwd
        print("you have signed up successfully")
        print('\n')
        self.menu()

    def signin(self):
        if self.user_name =='' and self.password=='':
            print(f"Please signup first by pressing 1 in the main menu")
        else:
            uname = input("Enter the user name: ")
            pwd = input("Enter the password here: ")
            if self.user_name==uname and self.password==pwd:
                print(f"You have signed in successfully..")
                self.loggedin =True
            else:
                print("Please input correct credentials..")  
            print("\n")
            self.menu()

    def my_post(self):
        if self.loggedin==True:
            txt = input("Enter the post: ")
            print(f"The post has been posted: ")
        else:
            print("You first need to signin...")

        print("\n")
        self.menu()

    def sendmsg(self):
        if self.loggedin==True:
            txt=input("Enter the message here: ")
            friend=input("Whom to send? ")      
            print(f"You message has been sent to your friend {friend}")

        else:
            print("You need to signin first and then only you can post anything: ")
            print("\n")
            self.menu()         



obj = chatbook()         