#Importing built-in sqlite db library
import sqlite3
from config import DB_FILE

#1-Connect sqlite db to file
con = sqlite3.connect(DB_FILE)

#2-cursor object is used for executing sql queries
cur = con.cursor()

#3-Create a table 'food-order'
food_order = """ 
           create table if not exists items(
                id integer primary key autoincrement, 
                item varchar(20) not null,
                status varchar(20) not null) 
            """
#4-It tells the cursor to run table creation query i have wrote above
cur.execute(food_order)

#5-It save changes . If we don't commit it , our table will stay in temporary memory & can get deleted
con.commit()

#6-Closing the connection will free up system resources
con.close()