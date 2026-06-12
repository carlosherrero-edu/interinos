import mariadb
from constantes import maria_config
# Database connection details
db_config = {
    'user': 'carlos',
    'password': 'Ara2006mi',
    'host': 'localhost',
    'database': 'adjudicaciones',
    'port': 3306  # Standard port for MariaDB
}
# Establishing the connection
conn = mariadb.connect(**maria_config)
# Create a cursor to execute queries
cursor = conn.cursor()
# Define the SQL query
sql_query = "select * from Cuerpo"
# Execute the query
cursor.execute(sql_query)
# Fetch results
results = cursor.fetchall()
# Display data
for row in results:
    print(row)

cursor.close()
conn.close()