class auth_error(Exception):
    pass

password = '12345'
attempts = 0

while True:
    p = input('Enter password: ')
    
    try:
        if p == password:
            print('User logged in')
            break

        attempts += 1

        if attempts == 3:
            raise auth_error()

        print(f"Try again! {3 - attempts} attempts left !!")

    except auth_error:
        print('Too many attempts. User disabled!!')
        break