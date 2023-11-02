import sqlite3



def get_pass(username):
    conn = sqlite3.connect('laligadb.sqlite')
    sql = 'SELECT PASSWORD from USERS WHERE USERNAME=?'
    values = [username]
    cursor = conn.execute(sql, values)
    password = []
    for row in cursor:
        password.append(row[0])

    return password[0]



