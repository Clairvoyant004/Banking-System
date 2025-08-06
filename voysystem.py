import smtplib,random,datetime
from email.mime.text import MIMEText



class VoyBank():
    def __init__(self,filepath):
        self.filepath = filepath
        with open(filepath,'r') as file:
            self.balance = int(file.read())
    
    password = ''
    mail = ''
    def open(self):
        op_inp = input("Hello, welcome to VoyBank. Input your mail")
        if op_inp != '':
            otp = random.randint(0,6)
            t = 0
            sender_mail = "ojooluwaseun1973@gmail.com"
            sender_password = "hijj okeb qwmp gvaw"

            recipient = op_inp

            subject = "Your OTP"
            body = str(otp)

            msg = MIMEText(body, 'html')
            msg['Subject'] = subject
            msg['From'] = sender_mail
            msg['To'] = recipient

            server = smtplib.SMTP('smtp.gmail.com', 567)
            server.ehlo()
            server.starttls()
            server.login(sender_mail, sender_password)
            server.sendmail(sender_mail,recipient, msg.as_string())
            server.quit()

            verify_otp = input("What is the OTP? \n")
            if int(verify_otp) == otp:
                pass_inp = input("Congratulations you have been verified! Now input your password")
                if pass_inp != '':
                    self.password = pass_inp
                    self.mail = op_inp
                    print("Account Opened!")
                    self.run()
                else:
                    print("Input the goddamn password")
            else:
                if t <= 2:
                    print("Wrong OTP!!")
                    t = t+1
                else:
                    print("Session ended!")
                    self.open()
        else:
            print("Input your email")
            self.open

    def commit(self):
        with open(self.filepath,'w') as file:
            file.write(str(self.balance))

    def withdraw(self,amount,file):
        if int(self.balance) >= int(amount):
           self.balance = self.balance - amount
           self.commit()
           with open(file,'w') as withdile:
               withdile.write(f"WITHDRAWAL: Your just took out {amount}. {datetime.datetime.now()} \n")
        else:
            print("Insufficient balance")

    def deposit(self,amount,file):
        self.balance = self.balance + amount
        self.commit()
        with open(file,'w') as depofile:
            depofile.write(f"DEPOSIT: You just dropped in {amount}. {datetime.datetime.now()} \n")

    def run(self):
        inp = input("Hello and welcome to VoyBank.\n 1. Open an account\n 2. Login your account.")
        if inp == '1':
            self.open()
        elif inp == '2':
            dmail = input("Input your mail")
            if dmail != '':
                password = input("Input your password")
                if dmail == self.mail and password == self.password:
                    ninp = input("Logged in! \n 1. Withdraw. \n 2. Deposit \n 3. View Balance \n")
                    if ninp == "1":
                        aminp = input("Amount? \n")
                        if aminp != '':
                            aminp = int(aminp)
                            self.withdraw(aminp,"notify.txt")
                        else:
                            print("Error! Amount type not valid!")
                            self.run()
                    elif ninp == "2":
                        aminp = input("Amount? \n")
                        if aminp != '':
                            aminp = int(aminp)
                            self.deposit(aminp,"notify.txt")
                        else:
                            print("Error! Amount type not valid!")
                            self.run()
                    elif ninp == "3":
                        print(self.balance)
                        self.run()
                else:
                    print("Invalid Info")
                    self.run()
            else:
                print("Input your mail")
                self.run()
        else:
            print("Invalid option")
            self.run()


vbfunc = VoyBank("treasury.txt")
vbfunc.run()