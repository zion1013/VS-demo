import sqlite3

#define connection
def create_connection():
    conn=sqlite3.connect('Currency.db')
    return conn

#define currencies database
def Currencies():
    conn=create_connection()
    cursor=conn.cursor()
    cursor.execute(
        '''
        CREATE TABLE IF NOT EXISTS Currencies (
            Curr_name TEXT not null,
            Target_curr Text not null,
            Curr_rate decimal NOT NULL,
            Tar_Curr_Inventory decimal
        )
    ''')
    conn.commit()
    conn.close()

#define customers database
def Customers():
    conn=create_connection()
    cursor=conn.cursor()
    cursor.execute(
            '''
            CREATE TABLE IF NOT EXISTS Customers (
                Cus_id TEXT PRIMARY KEY,
                Cus_name TEXT NOT NULL
            )
        ''')
    conn.commit()
    conn.close()


#define transaction details
def Trans_details():
    conn=create_connection()
    cursor=conn.cursor()
    cursor.execute(
                    '''
                    CREATE TABLE IF NOT EXISTS Trans_details (
                        Trans_Date date PRIMARY KEY,
                        Cus_id TEXT NOT NULL,
                        Cus_name TEXT NOT NULL,
                        Curr_name TEXT NOT NULL,
                        Target_name  TEXT NOT NULL,
                        Trans_Amount int
                    )
                ''')
    conn.commit()
    conn.close()
    
