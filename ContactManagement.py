import mysql.connector
def create_contact():
    name = input("Enter the Name : ")
    phone = input("Enter the Phone : ")
    email = input("Enter the E-mail : ")
    data = (name, phone, email)
    database = mysql.connector.connect(
        user="root",
        password="explorer@NK18",
        host="127.0.0.1",
        database="contactmanagement",
        port=3306
    )
    cursorObj = database.cursor()
    query = "INSERT INTO CONTACTs (CONTACT_NAME, PHONE_NUMBER, E_MAIL) VALUES (%s, %s, %s)"
    cursorObj.execute(query, data)
    database.commit()
    print(f"\n{name} has been Created Successfully!")
    cursorObj.close()
    database.close()
def search_contact():
    found = False
    print("\nChoose parameter to search")
    print("1.Name  |  2.Phone  |  3.E-mail")
    try:
        search_element = int(input("Enter choices as per the above : "))
        database = mysql.connector.connect(
            user="root",
            password="explorer@NK18",
            host="127.0.0.1",
            database="contactmanagement",
            port=3306
        )
        cursorObj = database.cursor()
        if search_element == 1:
            searched_name = input("Enter the Name : ")
            query = "SELECT * FROM CONTACTs WHERE CONTACT_NAME=%s"
            cursorObj.execute(query, (searched_name,))
            found = True
        elif search_element == 2:
            searched_phone = input("Enter the Phone : ")
            query = "SELECT * FROM CONTACTs WHERE PHONE_NUMBER=%s"
            cursorObj.execute(query, (searched_phone,))
            found = True
        elif search_element == 3:
            searched_email = input("Enter the E-mail : ")
            query = "SELECT * FROM CONTACTs WHERE E_MAIL=%s"
            cursorObj.execute(query, (searched_email,))
            found = True
        if found:
            results = cursorObj.fetchall()
            if results:
                for row in results:
                    print(row)
            else:
                print("Contact is not in the Contact List")
        else:
            print("Invalid search parameter chosen.")
        cursorObj.close()
        database.close()
    except (ValueError, TypeError):
        print("Please enter a valid option")
def update_contact():
    found = False
    search = input("Enter the exact current Name, Phone, or Email you want to update: ")
    print("\nWhat do you want to update it to?")
    print("1.Name  |  2.Phone  |  3.E-mail ")
    try:
        option = int(input("Enter choices as per the above : "))
        database = mysql.connector.connect(
            user="root",
            password="explorer@NK18",
            host="127.0.0.1",
            database="contactmanagement",
            port=3306
        )
        cursorObj = database.cursor()
        if option == 1:
            updated_name = input("Enter the Updated name : ")
            query = "UPDATE CONTACTs SET CONTACT_NAME=%s WHERE CONTACT_NAME=%s"
            cursorObj.execute(query, (updated_name, search))
            found = True
        elif option == 2:
            updated_phone = input("Enter the Updated phone : ")
            query = "UPDATE CONTACTs SET PHONE_NUMBER=%s WHERE PHONE_NUMBER=%s"
            cursorObj.execute(query, (updated_phone, search))
            found = True
        elif option == 3:
            updated_email = input("Enter the Updated e-mail : ")
            query = "UPDATE CONTACTs SET E_MAIL=%s WHERE E_MAIL=%s"
            cursorObj.execute(query, (updated_email, search))
            found = True
        if found:
            database.commit()
            if cursorObj.rowcount > 0:
                print("Contact updated successfully!")
            else:
                print(f"Could not find '{search}' in the database to update.")
        cursorObj.close()
        database.close()
    except (ValueError, TypeError):
        print("Please enter a valid option")
def display_contact():
    database = mysql.connector.connect(
        user="root",
        password="explorer@NK18",
        host="127.0.0.1",
        database="contactmanagement",
        port=3306
    )
    cursorObj = database.cursor()
    cursorObj.execute("SELECT * FROM CONTACTs")
    results = cursorObj.fetchall()
    print("\n--- All Contacts ---")
    for row in results:
        print(row)
    print("--------------------")
    cursorObj.close()
    database.close()
while True:
    print("\n1.Create | 2.Search | 3.Update | 4.Display | 5.Exit")
    try:
        option = int(input("Enter the option as per Above : "))
        if option == 1:
            create_contact()
        elif option == 2:
            search_contact()
        elif option == 3:
            update_contact()
        elif option == 4:
            display_contact()
        elif option == 5:
            print("Exiting...")
            break
        else:
            print("Invalid option. Please choose 1-5.")
    except ValueError:
        print("Please enter a valid numerical option")