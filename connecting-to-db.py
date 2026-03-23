# this will allow me to query the database
import sqlite3

#this allows me to view my data in a prettier tabular format
import pandas as pd

#opeing a connection to the database
conn = sqlite3.connect("data.sqlite")

#what can actually execute commands
# cur = conn.cursor()

#execute the first command
df = pd.read_sql("""SELECT * FROM offices;""", conn)

print(df)

print(type(df))

# table_names = cur.fetchall()

# print(table_names)

# offices = cur.execute().fetchall()
# description = cur.description

# print(description)

# df = pd.DataFrame(
#    data = offices,
#    columns = [x[0] for x in description]
# )

# print(df)

conn.close()
