# Write a Python program to create a login system using
# username and password stored in a file.


File = 'Credential.txt'


def signup():
    username = input('Create Username: ')
    passwors = input('Create Password: ')

    with open(File , 'a') as file:
        file.write(username + ':' + passwors +'\n')
    print('Signed Up successfully!')


def login():
    username = input('Enter username: ')
    password = input('Enter passwoed: ')
    

    found = False

    try:

        with open(File , 'r') as file:
            for line in file:
                user , ps = line.strip().split(':')
                if user == username and ps== password:
                    found = True
                    break

        if found:
            print('Login successfully!')
        else:
            print('Oooop!Invalid Credentials!')
    except FileNotFoundError:
        print('No User registered yet!')

    

while True:
    print('\n Whats you want!')
    print('1. Sign Up ')
    print('2. Login')
    print('3.Exit')
    choice = input('Enter your choice: ')

    if choice == '1':
        print('----- Signup-----')
        signup()
    elif choice == '2':
        print('----- Login-----')
        login()
    elif choice == '3':
        print('Good bye!')
        break
    else:
        print('Invalid choice.. \n Try again ')




        

    
