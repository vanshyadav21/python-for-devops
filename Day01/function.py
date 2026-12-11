import psutil

def authorisation():
    name= input("Enter username:")
    while name != "vansh":
        print("you're not authorised user,Try again")
        name= input("Enter username:")
    print(f" you're authorised user username is : {name}")

def check_cpu_threshold():
    cpu = int(input("Enter your cpu thresholid: "))
    print("user cpu threshold is :", cpu)
    current_cpu= psutil.cpu_percent(interval=1)
    print("current cpu threshold:",current_cpu)

    if current_cpu < cpu:
        print(" CPU Alert sending email notfication... ")
    else:
        print("save to use ")
if __name__ == "__main__":
    authorisation()
    check_cpu_threshold()    