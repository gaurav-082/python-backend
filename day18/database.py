import sqlite3

def connect_db():

    connection = sqlite3.connect("day18/company.db")

    cursor = connection.cursor()

    cursor.execute("PRAGMA foreign_keys = ON")

    return connection, cursor

def create_tables():

    connection, cursor = connect_db()

    try:

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS accounts(
            account_id INTEGER PRIMARY KEY,
            account_holder TEXT NOT NULL,
            balance REAL NOT NULL CHECK(balance >= 0)    
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions(
            transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
            account_id INTEGER,
            transaction_type TEXT NOT NULL,
            amount REAL NOT NULL CHECK(amount > 0),
            description TEXT,
            transaction_date TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (account_id) REFERENCES accounts(account_id)
        )
        """)
        connection.commit()
    finally:
        connection.close()

def create_account():

    connection, cursor = connect_db()

    try:
        account_id = int(input("Enter Account ID: "))

        if account_id <= 0:
            print("Account ID must be postive number")
            return
        
        account_holder = input("Enter Account Holder Name: ").strip()

        if not account_holder:
            print("Account Holder name must not be empty")
            return
        balance = float(input("Enter Initial Deposit: "))

        if balance <= 0:
            print("Balance amount must be postive.")
            return
        cursor.execute("""
            INSERT INTO accounts
            (account_id, account_holder, balance)
            VALUES (?, ?,?)""",
            (account_id, account_holder, balance)
            )
        connection.commit()

        if cursor.rowcount > 0:
            print("Account created successfully!")

    except sqlite3.IntegrityError:
        print("Account id already exists in the database")
    except ValueError:
        print("Enter the value in the correct format")
    finally:
        connection.close()

def get_all_accounts():

    connection, cursor = connect_db()

    try:
        cursor.execute("SELECT * FROM accounts")
        account_data = cursor.fetchall()
        return account_data
    finally:
            connection.close()

def get_account_balance(account_id):
    connection, cursor = connect_db()

    try:
        cursor.execute(
            "SELECT * FROM accounts WHERE account_id = ?",(account_id,))

        result = cursor.fetchone()

        if result is None:
            return None
        

        return result[2]
    
    finally:
            connection.close()

def deposit_money(account_id, amount):

    connection, cursor = connect_db()

    try:
        if amount <=0:
            print("Deposit amount must be positive")
            return

        cursor.execute("BEGIN TRANSACTION")

        cursor.execute("""
            UPDATE accounts
            SET balance = balance + ?
            WHERE account_id = ?
        """,
        (amount, account_id))


        if cursor.rowcount <= 0:
            raise ValueError("Account ID not exists")

        cursor.execute("""
            INSERT INTO transactions
            (account_id, transaction_type, amount, description)
            VALUES(?,?, ?, ?)
        """,(account_id, "DEPOSIT", amount, "Money deposited")
        )

        connection.commit()
        print(f"Amount ₹{amount} has been deposited successfully to Account ID {account_id}.")
    
    except sqlite3.Error as error:
        connection.rollback()
        print("Transaction failed:", error)

    except ValueError as e:
        connection.rollback()
        print("Transaction failed:", e)

    finally:
        connection.close()

def withdraw_money(account_id, amount):

    connection, cursor = connect_db()

    try:
        if amount <=0:
            print("Withdrawal amount must be positive")
            return

        cursor.execute("BEGIN IMMEDIATE")

        cursor.execute("""
            SELECT balance
            FROM accounts
            WHERE account_id = ?
        """, (account_id,))

        result = cursor.fetchone()

        if result is None:
            print("Account does not exist.")
            connection.rollback()
            return

        balance = result[0]

        if balance >= amount:

            cursor.execute("""
                UPDATE accounts
                SET balance = balance - ?
                WHERE account_id = ?
            """,
            (amount, account_id))


            if cursor.rowcount <= 0:
                raise ValueError("Account ID not exists")

            cursor.execute("""
                INSERT INTO transactions
                (account_id, transaction_type, amount, description)
                VALUES(?,?, ?, ?)
            """,(account_id, "WITHDRAWAL", amount, "Money withdrawn")
            )

            connection.commit()
            print(f"Amount ₹{amount} has been successfully withdrawn from Account ID {account_id}.")
        else:
            connection.rollback()
            print("There is not sufficient balance.")
            return 
    
    except sqlite3.Error as error:
        connection.rollback()
        print("Transaction failed:", error)

    except ValueError as e:
        connection.rollback()
        print("Transaction failed:", e)

    finally:
        connection.close()
        
def transfer_money(sender_id, receiver_id, amount):

    connection, cursor = connect_db()

    try:

        cursor.execute("BEGIN IMMEDIATE")

        if amount <= 0:
            print("Amount must be positive")
            connection.rollback()
            return 

        if sender_id == receiver_id:
            print("Sender ID and Receiver ID must be different.")
            connection.rollback()
            return

        cursor.execute("""
            SELECT balance
            FROM accounts
            WHERE account_id = ?
            """, (sender_id,))
        result = cursor.fetchone()

        if result is None:
            print("Sender account id does not exist.")
            connection.rollback()
            return
        balance = result [0]

        cursor.execute("""
            SELECT balance
            FROM accounts
            WHERE account_id = ?
            """, (receiver_id,))
        data = cursor.fetchone()

        if data is None:
            print("Receiver account id does not exist.")
            connection.rollback()
            return

        if balance >= amount:

            cursor.execute("""
                UPDATE accounts
                SET balance = balance - ?
                WHERE account_id = ?
            """,
            (amount, sender_id))

            if cursor.rowcount <= 0:
                raise ValueError("Sender Account ID not exists")

            cursor.execute("""
                INSERT INTO transactions
                (account_id, transaction_type, amount, description)
                VALUES(?,?, ?, ?)
            """,(sender_id, "TRANSFER_OUT", amount, "Money transferred out")
            )

        else:
            connection.rollback()
            print("There is not sufficient balance in the account to proceed transfer money.")
            return 

        cursor.execute("""
            UPDATE accounts
            SET balance = balance + ?
            WHERE account_id = ?
            """,
            (amount, receiver_id))
        
    
        if cursor.rowcount <= 0:
            raise ValueError("Receiver Account ID not exists")
        
        cursor.execute("""
            INSERT INTO transactions
            (account_id, transaction_type, amount, description)
            VALUES(?,?, ?, ?)
            """,(receiver_id, "TRANSFER_IN", amount, "Money received")
            )
        
        connection.commit()

        print(f"Amount ₹{amount:.2f} has been successfully transferred from Sender ID {sender_id} to Receiver ID {receiver_id}.")
            
    except sqlite3.Error as error:
        connection.rollback()
        print("Transaction failed:", error)
        
    except ValueError as e:
        connection.rollback()
        print("Transaction failed:", e)

    finally:
        connection.close()  

def get_transaction_history(account_id):

    connection, cursor = connect_db()

    try:
        cursor.execute("""
            SELECT * 
            FROM transactions
            WHERE account_id = ?
            ORDER BY transaction_date DESC
        """, (account_id,))

        result = cursor.fetchall()
        return result
    
    finally:
        connection.close()  
