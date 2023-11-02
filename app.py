from flask import *
import db_laliga
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash
from LOGIN import *

app = Flask(__name__)
app.config['SESSION_PERMANENT'] = False
app.config['SESSION_TYPE'] = 'filesystem'
app.secret_key = 'xcnbwedfmsas'




def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not 'username' in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session['rol'] == 1:
            return render_template('deny.html')
        return f(*args, **kwargs)
    return decorated_function



@app.route('/users') #pagina gestion usuarios
@login_required
@admin_required
def users_admin():
    users = db_laliga.get_usernames()
    return render_template('admin_users.html',datos=users)

@app.route('/logout') #logout
def logout():
    if 'username' in session:
        session.pop('username')
    return redirect(url_for('index'))

@app.route('/login', methods=['GET', 'POST']) #login
def login():
    try:
        if request.method == 'GET':                 # Try-Except para evitar un cuelge en caso d introducir los datos erroneamente
            return render_template('login.html')
        else:
            username = request.form['username']
            password = request.form['password']

            if username and password == 'admin':
                DBuser = get_pass(username)
                if check_password_hash(DBuser, password):
                    rol = db_laliga.get_role(username)
                    session['rol'] = rol
                    return redirect('/force/'+username)
                else:
                    return redirect('/login')

            DBuser = get_pass(username)
            if check_password_hash(DBuser, password):
                rol = db_laliga.get_role(username)
                session['rol'] = rol

                session['username'] = username
                return redirect('/')
    except Exception:
        return redirect('/login')

@app.route('/force/<username>',methods=['GET','POST']) #forzar cambio contraseña
@admin_required
def force(username):
        if request.method == 'GET':
            perfil = db_laliga.get_user(username)
            return render_template('change.html', datos = perfil)

        else:
            nombre = request.form['nombre']
            apellido = request.form['apellido']
            edad = request.form['edad']
            rol = request.form['rol']
            password = request.form['password']
            password = generate_password_hash(password)

            db_laliga.adv_user(nombre,apellido,edad,rol,password,username)
            return redirect('/users')



@app.route('/perfil/<username>') #perfil
@login_required
def perfil(username):
        perfil = db_laliga.get_user(username)
        return render_template('perfil.html', datos=perfil)


@app.route('/edit/<username>',methods=['GET','POST']) #editar perfil
@login_required
def editar(username):
        if request.method == 'GET':
            if session['username'] != username:
                return render_template('deny.html')
            perfil = db_laliga.get_user(username)
            return render_template('editar_perfil.html', datos = perfil)

        else:

            nombre = request.form['nombre']
            apellido = request.form['apellido']
            edad = request.form['edad']

            db_laliga.update_user(nombre,apellido,edad,username)
            return redirect('/')

@app.route('/admin/<username>',methods=['GET','POST']) #editar perfil (opciones avanzadas)
@login_required
@admin_required
def admin(username):
        if request.method == 'GET':
            perfil = db_laliga.get_user(username)
            return render_template('advanzed_edit.html', datos = perfil)

        else:
            nombre = request.form['nombre']
            apellido = request.form['apellido']
            edad = request.form['edad']
            rol = request.form['rol']
            password = request.form['password']
            password = generate_password_hash(password)

            db_laliga.adv_user(nombre,apellido,edad,rol,password,username)
            return redirect('/users')

@app.route('/admin_register',methods=['GET','POST']) #Crear cuenta (avanzado)
@login_required
@admin_required
def crear_cuenta():
    if request.method == 'GET':
        return render_template('admin_register.html')
    else:
        username = request.form['username']
        password = request.form['password']
        epassword = generate_password_hash(password)

        nombre = request.form['nombre']
        apellido = request.form['apellido']
        edad = request.form['edad']
        rol = request.form['rol']

        db_laliga.register_rol(username, epassword, nombre, apellido, edad,rol )
        return redirect('/users')



@app.route('/admin_del/<username>') #Borrar user (modo admin)
@login_required
@admin_required
def admin_delete(username):
        db_laliga.del_user(username)
        if session['username'] == username:
            return redirect('/logout')
        return redirect('/users')


@app.route('/delete/<username>') #Darse de baja, exclusivo del usuario en sesion
@login_required
def eliminar(username):
    if session['username'] != username:
        return render_template('deny.html')
    else:
        db_laliga.del_user(username)
        return redirect('/logout')




@app.route('/registro', methods=['GET', 'POST']) #registro
def register():
    if request.method == 'GET':
        return render_template('register.html')
    else:
        username = request.form['username']
        password = request.form['password']
        epassword = generate_password_hash(password)

        nombre = request.form['nombre']
        apellido = request.form['apellido']
        edad = request.form['edad']

        db_laliga.register(username, epassword, nombre, apellido, edad)
        return redirect('/')



@app.route('/')
@login_required
def index():
    return render_template('index.html')


@app.route('/jugadores/')
@login_required
def jugadores():

    jugadores = db_laliga.get_jugadores()


    return render_template('jugadores.html', datos=jugadores)


@app.route('/jugadores/<id>')
@login_required
def jugador(id):
    jugadores = db_laliga.all_jugador(id)
    return render_template('jugador.html', datos=jugadores)


@app.route('/insert_jugador', methods=['GET', 'POST'])
@login_required
@admin_required
def insert_jugador():
    if request.method == 'GET':
        clubes = db_laliga.get_club()
        return render_template('insert_jugador.html', clubes=clubes)
    else:
        club = request.form['codclub']
        nombre = request.form['nombre']
        nacionalidad = request.form['nacionalidad']
        dorsal = request.form['dorsal']
        posicion = request.form['posicion']
        imagen = request.form['imagen']

        db_laliga.insert_jugador(nombre,club,nacionalidad,dorsal,posicion,imagen)


        return redirect('/jugadores')


@app.route('/insert_stats', methods=['GET', 'POST'])
@login_required
@admin_required
def insert_stats():
    if request.method == 'GET':
        jugadores = db_laliga.get_jugadores()
        return render_template('insert_stats.html', jugadores=jugadores)

    if request.method == 'POST':
        jugador = request.form['codjug']
        goles = request.form['goles']
        asistencias = request.form['asistencias']
        apariciones = request.form['apariciones']
        t_amarilla = request.form['t_amarilla']
        d_amarilla = request.form['d_amarilla']
        t_roja = request.form['t_roja']

        db_laliga.insert_stats(jugador, goles, asistencias, apariciones, t_amarilla, d_amarilla, t_roja)

        return redirect('/jugadores')


@app.route('/clubes/')
@login_required
def clubes():

    clubes = db_laliga.get_club()
    estadios = db_laliga.get_estadios()

    return render_template('clubes.html', datos=clubes, datos2=estadios)


@app.route('/clubes/<id>')
@login_required
def club(id):
    estadios = db_laliga.get_estadios(id)

    return render_template('estadio.html', datos=estadios)


@app.route('/insert_club', methods=['GET', 'POST'])
@login_required
@admin_required
def insert_club():
    if request.method == 'GET':
        return render_template('insert_club.html')
    else:
        nombre = request.form['nombre']
        escudo = request.form['escudo']
        presidente = request.form['presidente']
        db_laliga.insert_club(nombre, escudo, presidente)

        return redirect('/clubes')


@app.route('/insert_estadio', methods=['GET', 'POST'])
@login_required
@admin_required
def insert_estadio():
    if request.method == 'GET':
        clubes = db_laliga.get_club()
        return render_template('insert_estadio.html', clubes=clubes)

    if request.method == 'POST':
        club = request.form['codclub']
        nombre = request.form['nombre']
        direccion = request.form['direccion']
        capacidad = request.form['capacidad']
        imagen = request.form['imagen']

        db_laliga.insert_estadio(club, nombre, direccion, capacidad, imagen)

        return redirect('/clubes')


@app.route('/jugadores/<id>/delete')
@login_required
@admin_required
def del_jugador(id):

    db_laliga.del_jugador(id)
    db_laliga.del_stats(id)

    return redirect('/jugadores')


@app.route('/clubes/<id>/delete')
@login_required
@admin_required
def del_clubes(id):

    db_laliga.del_club(id)
    db_laliga.del_estadio(id)

    return redirect('/clubes')


if __name__ == '__main__':
    app.run()
