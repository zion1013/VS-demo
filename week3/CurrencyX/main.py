import sys
sys.path.append('.')
from decimal import Decimal
from database import create_connection,Currencies,Customers,Trans_details
from management import Customers_c,Currencies_c,Transactions_c # pyright: ignore[reportMissingModuleSource]

def initialize_cus():
    c=Customers_c('C001')
    c.add_cus('Tom')
    c1=Customers_c('C002')
    c1.add_cus('Jim')

def initialize_curr():
    c=Currencies_c('USD','RMB',6.83254)
    c.add_curr(9863.43)
    c1=Currencies_c('USD','EUD',0.8432)
    c1.add_curr(3286.97)
    c2=Currencies_c('EUD','RMB',8.0372)
    c2.add_curr(57363.88)
    c3=Currencies_c('RMB','JPY',20.832)
    c3.add_curr(437286.33)
    c5=Currencies_c('RMB','KRD',200.882)
    c5.add_curr(3267462.32)


def menu():
    print("\n==== Welcome To The Currency Exchange System ====")
    print(' '*100)
    print('---------------Customers Management----------------')
    print("1. Add Customers")
    print("2. Delete Customers")
    print('3. View Customers List')
    print('----------------Currency Management----------------')
    print("4. Add Currencies")
    print("5. Modify Currency Rate")   
    print("6. View Currencies List")
    print('--------------Transaction Management---------------')   
    print("7. Exchange Currencies")
    print('8. Transaction Details')
    print(' '*100)
    print("9. Exit System")

def main():
    menu()
    Currencies()
    Customers()
    Trans_details()
    initialize_curr()
    initialize_cus()
    while True:
        choice= input("Select an option from (1-9): ")
        if choice=='1':
            cus_id=input('Please input New Customer ID:')
            name=input('Please input New Customer Name:')
            c=Customers_c(cus_id)
            c.add_cus(name)
            print(f'The Customer {name} added sucessfully')
        elif choice=='2':
            cus_id=input('Please input Customer ID you want to delete:')
            name=input('Please input Customer Name you want to delete:')
            c=Customers_c(cus_id)
            c.del_cus()
            print(f'The Customer {name} deleted sucessfully')
        elif choice=='3':
            print('All customers information is as below')
            c=Customers_c()
            c.view_cus()
        elif choice=='4':
            curr_name=input('Please input Currency:')
            tar_name=input('Please input Target Currency name:')
            rate=Decimal(input('Please input the exchange rate between the two currencies:'))
            tar_inventory=Decimal(input('Please enter the inventory amount of the Target Currency:'))
            c=Currencies_c(curr_name,tar_name,rate)
            c.add_curr(tar_inventory)
            print(f'Currency {curr_name} convert to Currency {tar_name}  information added sucessfully')
        elif choice=='5':
            curr_name=input('Please input Currency:')
            tar_name=input('Please input Target Currency name:')
            new_rate=Decimal(input('Please input the NEW exchange rate between the two currencies:'))
            c=Currencies_c(curr_name,tar_name,new_rate)
            c.modify_curr_rate()
        elif choice=='6':
            print('All currency exchange information is as follows')
            c=Currencies_c()
            c.view_curr_list()  
        elif choice=='7':
            print('Starting the currency exchange process......')
            cus_id=input('Please input Customer ID:')
            cus_name=input('Please input Customer name:')
            curr_name=input('Please enter the currency you currently hold::')
            target_name=input('Please enter the currency you want to exchange:')
            amount=Decimal(input('Please enter the amount you want to exchange:'))
            c=Transactions_c(cus_id,cus_name,curr_name,target_name)  
            c.Transact(amount)
        elif choice=='8':
            print('All currency exchange information is as follows')
            c=Transactions_c()
            c.view_trans_list()  
        elif choice=='9':
            print('System out!')
            break
        else:
            print('Invalid input,please select from 1-9')

if __name__ == "__main__":
    main()