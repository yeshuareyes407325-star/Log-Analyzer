from flask import Flask, jsonify, render_template, request, redirect, url_for
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user
import sqlite3

app = Flask(__name__)

app.secret_key = "my_super_secret_password"

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

class User(UserMixin):
    def __init__(self, id):
        self.id = id

@login_manager.user_loader
def load_user(user_id):
    return User(user_id)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method =='POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == 'admin' and password == 'secret123':
            user = User(id=1)
            login_user(user)
            return redirect(url_for('home'))
        else:
            return "<h3>Invalid credentials. Try again. <h3>"
    return '''
        <h2>Log Analyzer Login<h2>
        <form method="post">
            <p>Username: <input type=text name=username></p>
            <p>Password: <input type=password name=password></p>
            <p><input type=submit value=Login></p>
    '''
@app.route('/')
@login_required
def home():
    return render_template('dashboard.html')

@app.route('/api/data')
@login_required
def get_data():
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()

    query = """
    SELECT level, COUNT(*)
    FROM logs
    GROUP BY level;
    """

    cursor.execute(query)
    results = cursor.fetchall()
    connection.close()

    data_dictionary = {}
    for row in results:
        level_name = row[0]
        count = row[1]
        data_dictionary[level_name] = count
    return jsonify(data_dictionary)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return "<h3>You have been logged out.</h3> <a href='/login'>Log back in</a>"
if __name__ == '__main__':
    app.run(debug=True)