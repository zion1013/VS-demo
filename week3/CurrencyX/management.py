from database import create_connection
import sqlite3
from datetime import date

#define a class to managge cuntomers and currencies rate ,like add cuntomer delete customer,add currencies,delete currencies and modify rates
class Customers_c:
     def __init__(self,id=None):
         self.id=id

    #define functions to add,delete customers
     def add_cus(self,name):
         conn=create_connection()
         cursor=conn.cursor()
         cursor.execute('Select Cus_id from Customers where Cus_id= ?',(self.id,))
         Cus_id=cursor.fetchone()
         if Cus_id:
            print(f"Error: Customer id {self.id} already exists!")
         else:
            cursor.execute('INSERT INTO Customers (Cus_id, Cus_name) VALUES (?, ?)', (self.id, name))
            conn.commit() 
            print(f'Customer {self.id} created sucessfully')
         conn.close()

     def del_cus(self):
          conn=create_connection()
          cursor=conn.cursor()
          cursor.execute('Select Cus_id from Customers where Cus_id= ?',(self.id,))
          Cus_id=cursor.fetchone()
          if not Cus_id:
             print(f"Error: Customer id {self.id} does not exists!")
          else:
             cursor.execute('DELETE FROM Customers where  Cus_id= ?',(self.id,))
             conn.commit() 
             print(f'Customer {self.id} deleted sucessfully')
          conn.close()

     def view_cus(self):
          conn=create_connection()
          cursor=conn.cursor()
          cursor.execute('SELECT * FROM Customers')
          rows=cursor.fetchall()
          for i in rows:
              print(i)
          conn.close()


class Currencies_c:
    def __init__(self,name=None,target_curr=None,rate=None):
        self.name=name
        self.target_curr=target_curr
        self.rate=rate

    #define functions to add,delete customers
    def add_curr(self,inventory):
        conn=create_connection()
        cursor=conn.cursor()
        cursor.execute('Select Curr_name from Currencies where Curr_name= ? and Target_curr=? ',(self.name,self.target_curr))
        Curr_id=cursor.fetchone()
        if Curr_id:
            print(f"Error: Currency {self.name} convert to Target Curreny {self.target_curr} already exists!")
        else:
            cursor.execute('INSERT INTO Currencies (Curr_name,Target_curr,Curr_rate,Tar_Curr_Inventory) VALUES (?, ? , ?, ?)', (self.name,self.target_curr,float(self.rate),float(inventory)))
            conn.commit() 
            print(f'Currency {self.name} convert to Target Curreny {self.target_curr}  created sucessfully')
        conn.close()
    
    def modify_curr_rate(self):
        conn=create_connection()
        cursor=conn.cursor()
        cursor.execute('Select Curr_name from Currencies where Curr_name= ? and Target_curr= ?',(self.name,self.target_curr))
        Curr_name=cursor.fetchone()
        if not Curr_name:
            print(f"Error: Currency {self.name} convert to Target Curreny {self.target_curr} does not exists!")
        else:
            cursor.execute('UPDATE Currencies SET Curr_rate = ? where Curr_name= ? and Target_curr= ?',(self.rate,self.name,self.target_curr))
            conn.commit() 
            print(f'Currency {self.name}  convert to Target Curreny {self.target_curr} rate modified sucessfully')
        conn.close()

    def view_curr_list(self):
        conn=create_connection()
        cursor=conn.cursor()
        cursor.execute('SELECT * FROM Currencies')
        rows=cursor.fetchall()
        for i in rows:
            print(i)
        conn.close()
        


#define a class to manage transactions,including currencies exchanges
class Transactions_c:
    def  __init__(self,id=None,name=None,CurrName=None,TargetName=None):
        self.Cus_id=id
        self.Cus_name=name
        self.Curr_name=CurrName
        self.Target_name=TargetName

    def Transact(self,amount):
        conn=create_connection()
        cursor=conn.cursor()
        cursor.execute('Select Tar_Curr_Inventory from Currencies where Target_curr= ?',(self.Target_name,))
        Curr_inventory=cursor.fetchone()
        Curr_inv=Curr_inventory[0]
        if Curr_inv<amount:
             print(f"Insufficient stock of this currency {self.Target_name} !")
        else:
             print(f'You have successfully exchanged {amount} units of Currency {self.Target_name}.')
             remain_stock=Curr_inv-float(amount)
             cursor.execute('INSERT INTO Trans_details  (Trans_Date,Cus_id, Cus_name,Curr_name,Target_name,Trans_Amount) VALUES (?, ?,?,?,?,?)',(date.today(),self.Cus_id,self.Cus_name,self.Curr_name,self.Target_name,float(amount)))
             print(f'The transaction has been recorded')
             cursor.execute('UPDATE Currencies SET Tar_Curr_Inventory = ? where Target_curr= ?',(remain_stock,self.Target_name))
             conn.commit() 
             print(f'Currency {self.Target_name} inventory updated successfully.')
        conn.close()                 
        
    def view_trans_list(self):
            conn=create_connection()
            cursor=conn.cursor()
            cursor.execute('SELECT * FROM Trans_details')
            rows=cursor.fetchall()
            for i in rows:
                print(i)
            conn.close()