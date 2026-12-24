import sqlite3
from pathlib import Path

from flask import (
    Flask,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = "AiqSEWUao07HgckMIhfr8biHB6Fk0EqUHImK9gyTACVhcyXD4g2PoqQDm-qi3ntx"


DATABASE = Path(__file__).with_name("users.db")

def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    connection = get_db()
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            nickname TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
        """
    )
    connection.commit()
    connection.close()


init_db()


@app.route('/index')
@app.route('/')
def index():
    return render_template('index.html', user=session.get("user_id"))






@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        login_value = request.form.get("login", "").strip()
        password = request.form.get("password", "")

        connection = get_db()
        user = connection.execute(
            """
            SELECT id, email, nickname, password_hash
            FROM users
            WHERE email = ? OR nickname = ?
            """,
            (login_value.lower(), login_value),
        ).fetchone()
        connection.close()

        if user is None or not check_password_hash(
            user["password_hash"],
            password,
        ):
            flash("Неверная почта, никнейм или пароль.")
            return render_template("login.html")

        session.clear()
        session["user_id"] = user["id"]
        session["nickname"] = user["nickname"]

        return redirect(url_for("index"))

    return render_template("login.html")








@app.route("/account")
def account():
    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template('index.html', user=session.get("user_id"))






@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        nickname = request.form.get("nickname", "").strip()
        password = request.form.get("password", "")
        password_repeat = request.form.get("password_repeat", "")


        if not email or not nickname or not password or not password_repeat:
            flash("Заполни все поля.")
            return render_template("register.html")
        
        if len(password) < 8:
            flash("Пароль должен содержать минимум 8 символов", "error")
            return render_template("register.html")

        elif not any(char.isupper() for char in password):
            flash("Добавьте заглавную букву", "error")
            return render_template("register.html")

        elif not any(char.islower() for char in password):
            flash("Добавьте строчную букву", "error")
            return render_template("register.html")

        elif not any(char.isdigit() for char in password):
            flash("Добавьте цифру", "error")
            return render_template("register.html")
        
        elif not any(char in "!@#$%^&*?" for char in password):
            flash("Добавьте специальный символ", "error")
            return render_template("register.html")

        if password != password_repeat:
            flash("Пароли не совпадают.")
            return render_template("register.html")

        password_hash = generate_password_hash(password)
        connection = get_db()

        try:
            connection.execute(
                """
                INSERT INTO users (email, nickname, password_hash)
                VALUES (?, ?, ?)
                """,
                (email, nickname, password_hash),
            )
            connection.commit() 
        except sqlite3.IntegrityError:
            flash("Такая почта или никнейм уже зарегистрированы.")
            return render_template("register.html")
        finally:
            connection.close()

        flash("Регистрация прошла успешно. Теперь войди.", 'success')
        return redirect(url_for("login"))

    return render_template("register.html")









@app.route("/task")
def task():
    if 'user_id' not in session:
        flash('Зарегестрируйтесь, прежде чем посмотреть текущие задания.', 'error')
        return render_template("register.html")
    else:
        return render_template("card.html")



@app.errorhandler(404)
def pageNotFound(error):
    
    return render_template('page404.html'), 404





if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
