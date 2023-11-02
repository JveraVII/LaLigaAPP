import sqlite3


def get_jugadores(id=None):
    conn = sqlite3.connect('laligadb.sqlite')

    sql = 'SELECT codjug,JUGADORES.NOMBRE,CLUB,NACIONALIDAD,DORSAL,POSICION,IMAGEN,C.NOMBRE from JUGADORES JOIN CLUBES C on JUGADORES.CLUB = C.codclub'

    if id is not None:
        sql += ' WHERE codjug=' + id

    cursor = conn.execute(sql)
    jugadores = []

    for row in cursor:
        jugadores.append({
            'codjug': row[0],
            'Nombre': row[1],
            'Club': row[2],
            'Nacionalidad': row[3],
            'Dorsal': row[4],
            'Posicion': row[5],
            'Enlace_imagen': row[6],
            'Club_nombre': row[7]
        })

    conn.close()
    return jugadores


def get_stats(Jugador=None):
    conn = sqlite3.connect('laligadb.sqlite')

    sql = 'SELECT Jugador,goles,asistencias,apariciones,tarjetas_amarillas,doble_amarilla,tarjetas_rojas from ESTADISTICAS'

    if Jugador is not None:
        sql += ' WHERE e.Jugador=' + Jugador

    cursor = conn.execute(sql)
    stats = []


    for row in cursor:
        stats.append({
            'Jugador': row[0],
            'Goles': row[1],
            'Asistencias': row[2],
            'Apariciones': row[3],
            'T_amarillas': row[4],
            'Doble_a': row[5],
            'T_rojas': row[6]
        })

    conn.close()
    return stats


def get_club(id=None):
    conn = sqlite3.connect('laligadb.sqlite')

    sql = 'SELECT codclub,NOMBRE,ESCUDO,PRESIDENTE from CLUBES'

    if id is not None:
        sql += ' WHERE codclub=' + id

    cursor = conn.execute(sql)
    clubes = []

    for row in cursor:

        clubes.append({
            'codclub': row[0],
            'Nombre': row[1],
            'Escudo': row[2],
            'Presidente': row[3]
        })

    conn.close()
    return clubes


def get_estadios(Club=None):
    conn = sqlite3.connect('laligadb.sqlite')

    sql = 'SELECT CLUB,NOMBRE,DIRECCION,CAPACIDAD,IMAGEN from ESTADIOS'

    if Club is not None:
        sql += ' WHERE Club=' + Club

    cursor = conn.execute(sql)
    estadios = []

    for row in cursor:
        estadios.append({
        'Club': row[0],
        'Nombre': row[1],
        'Direccion': row[2],
        'Capacidad_maxima': row[3],
        'Imagen_estadio': row[4]
        })

    conn.close()
    return estadios

def all_jugador(id=None):
    conn = sqlite3.connect('laligadb.sqlite')
    sql = 'SELECT codjug,NOMBRE,CLUB,NACIONALIDAD,DORSAL,POSICION,IMAGEN,Jugador,goles,asistencias,apariciones,tarjetas_amarillas,doble_amarilla,tarjetas_rojas from JUGADORES JOIN ESTADISTICAS on JUGADORES.codjug = ESTADISTICAS.JUGADOR'

    if id is not None:
        sql += ' WHERE codjug=' + id

    cursor = conn.execute(sql)
    jugador = []

    for row in cursor:
        jugador.append({
            'codjug': row[0],
            'Nombre': row[1],
            'Club': row[2],
            'Nacionalidad': row[3],
            'Dorsal': row[4],
            'Posicion': row[5],
            'Enlace_imagen': row[6],
            'Jugador':row[7],
            'Goles': row[8],
            'Asistencias': row[9],
            'Apariciones': row[10],
            'T_amarillas': row[11],
            'Doble_a': row[12],
            'T_rojas': row[13]
        })
    conn.close()
    return jugador


def insert_club(nombre,escudo,presidente):
    conn = sqlite3.connect('laligadb.sqlite')
    sql = 'INSERT INTO CLUBES (NOMBRE,ESCUDO,PRESIDENTE) VALUES (?,?,?)'
    values = [nombre, escudo, presidente]
    conn.execute(sql, values)
    conn.commit()
    conn.close()

def insert_estadio(club, nombre, direccion, capacidad, imagen):
    conn = sqlite3.connect('laligadb.sqlite')
    sql = 'INSERT INTO ESTADIOS (CLUB,NOMBRE,DIRECCION,CAPACIDAD,IMAGEN) VALUES (?,?,?,?,?)'
    values = [club, nombre, direccion, capacidad, imagen]
    conn.execute(sql,values)
    conn.commit()
    conn.close()

def insert_jugador(nombre,club,nacionalidad,dorsal,posicion,imagen):
    conn = sqlite3.connect('laligadb.sqlite')
    sql = 'INSERT INTO JUGADORES (NOMBRE,CLUB,NACIONALIDAD,DORSAL,POSICION,IMAGEN) VALUES (?,?,?,?,?,?)'
    values = [nombre,club,nacionalidad,dorsal,posicion,imagen]
    conn.execute(sql,values)
    conn.commit()
    conn.close()


def insert_stats(jugador,goles,asistencias,apariciones,t_amarilla,d_amarilla,t_roja):
    conn = sqlite3.connect('laligadb.sqlite')
    sql = 'INSERT INTO ESTADISTICAS (JUGADOR,GOLES,ASISTENCIAS,APARICIONES,TARJETAS_AMARILLAS,DOBLE_AMARILLA,TARJETAS_ROJAS) VALUES (?,?,?,?,?,?,?)'
    values = [jugador,goles,asistencias,apariciones,t_amarilla,d_amarilla,t_roja]
    conn.execute(sql,values)
    conn.commit()
    conn.close()


def del_jugador(id):
    conn = sqlite3.connect('laligadb.sqlite')
    sql = 'DELETE FROM JUGADORES WHERE codjug =?'
    values = [id]
    conn.execute(sql,values)
    conn.commit()
    conn.close()

def del_club(id):
    conn = sqlite3.connect('laligadb.sqlite')
    sql = ' DELETE FROM CLUBES WHERE codclub =?'
    values = [id]
    conn.execute(sql, values)
    conn.commit()
    conn.close()


def del_stats(id):
    conn = sqlite3.connect('laligadb.sqlite')
    sql = 'DELETE FROM ESTADISTICAS WHERE Jugador =?'
    values = [id]
    conn.execute(sql, values)
    conn.commit()
    conn.close()


def del_estadio(id):
    conn = sqlite3.connect('laligadb.sqlite')
    sql = 'DELETE FROM ESTADIOS WHERE CLUB =?'
    values = [id]
    conn.execute(sql, values)
    conn.commit()
    conn.close()


def register(username, epassword, nombre, apellido, edad):

    conn = sqlite3.connect('laligadb.sqlite')
    sql = 'INSERT INTO USERS (USERNAME,PASSWORD,NOMBRE,APELLIDO,EDAD) VALUES (?,?,?,?,?)'
    values = [username, epassword,nombre,apellido,edad]
    conn.execute(sql, values)
    conn.commit()
    conn.close()

def register_rol(username, epassword, nombre, apellido, edad, rol):

    conn = sqlite3.connect('laligadb.sqlite')
    sql = 'INSERT INTO USERS (USERNAME,PASSWORD,NOMBRE,APELLIDO,EDAD, ROL) VALUES (?,?,?,?,?,?)'
    values = [username, epassword,nombre,apellido,edad,rol]
    conn.execute(sql, values)
    conn.commit()
    conn.close()

def get_user(username):
    conn = sqlite3.connect('laligadb.sqlite')

    sql = 'SELECT NOMBRE,APELLIDO,EDAD,USERNAME,ROL,PASSWORD from USERS WHERE USERNAME =?'

    value = [username]

    cursor = conn.execute(sql,value)
    perfil = []

    for row in cursor:
        perfil.append({
            'Nombre': row[0],
            'Apellido': row[1],
            'Edad': row[2],
            'Username': row[3],
            'Rol': row[4],
            'Password': row[5]

        })

    conn.close()
    return perfil


def get_role(username):

    conn = sqlite3.connect('laligadb.sqlite')
    sql = 'SELECT ROL FROM USERS WHERE USERNAME =?'
    value = [username]
    cursor = conn.execute(sql,value)
    rol = []
    for row in cursor:
        rol.append(row[0])

    return rol[0]

def update_user(nombre,apellido,edad,username):
    conn = sqlite3.connect('laligadb.sqlite')
    sql = 'UPDATE USERS SET nombre = ? ,apellido=? , edad=? where username=?'
    values = [nombre,apellido,edad,username]
    conn.execute(sql,values)
    conn.commit()
    conn.close()

def adv_user(nombre,apellido,edad,rol,password,username):
    conn = sqlite3.connect('laligadb.sqlite')
    sql = 'UPDATE USERS SET nombre = ? ,apellido=? , edad=? , ROL =?, PASSWORD = ? where username=?'
    values = [nombre,apellido,edad,rol,password,username]
    conn.execute(sql,values)
    conn.commit()
    conn.close()


def del_user(username):
    conn = sqlite3.connect('laligadb.sqlite')
    sql = ' DELETE FROM USERS WHERE USERNAME =?'
    values = [username]
    conn.execute(sql, values)
    conn.commit()
    conn.close()


def get_usernames():
    conn = sqlite3.connect('laligadb.sqlite')

    sql = 'SELECT USERNAME from USERS'

    cursor = conn.execute(sql)
    usernames = []

    for row in cursor:
        usernames.append({
            'Username': row[0]
        })

    conn.close()
    return usernames

