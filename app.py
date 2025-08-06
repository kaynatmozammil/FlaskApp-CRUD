from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configure SQLite database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize SQLAlchemy
db = SQLAlchemy(app)

# Define User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)

    def __repr__(self):
        return f'<User {self.name}>'

# Create the database tables
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    users = User.query.all()
    return render_template('index.html', users=users)

@app.route('/add', methods=['GET', 'POST'])
def add_user():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        new_user = User(name=name, email=email)
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_user.html')

@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update_user(id):
    user = User.query.get_or_404(id)
    if request.method == 'POST':
        user.name = request.form['name']
        user.email = request.form['email']
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('update_user.html', user=user)

@app.route('/delete/<int:id>')
def delete_user(id):
    user = User.query.get_or_404(id)
    db.session.delete(user)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)



# from flask import Flask, render_template, request, redirect, url_for
# import json
# app = Flask(__name__)


# def load_users():
#     with open('users.json', 'r') as f:
#         data = json.load(f)
#         return data.get("users", {}), data.get("counter", 1)
# tier_1_cities = ['Mumbai',"Delhi"]

# # Save users to file
# def save_users():
#     with open('users.json', 'w') as f:
#         json.dump({'users': users, 'counter': user_id_counter}, f)


# # Initialize from file
# users, user_id_counter = load_users()


# @app.route('/')
# def index():
#     return render_template('index.html', users=users)


# @app.route('/add', methods=['GET', 'POST'])
# def add_user():
#     global user_id_counter
#     if request.method == 'POST':
#         name = request.form['name']
#         email = request.form['email']
#         users[str(user_id_counter)] = {'name': name, 'email': email}
#         user_id_counter += 1
#         save_users()
#         return redirect(url_for('index'))
#     return render_template('add_user.html')


# @app.route('/update/<id>', methods=['GET', 'POST'])
# def update_user(id):
#     if id not in users:
#         return "User not found", 404

#     if request.method == 'POST':
#         name = request.form['name']
#         email = request.form['email']
#         users[id] = {'name': name, 'email': email}
#         save_users()
#         return redirect(url_for('index'))

#     return render_template('update_user.html', id=id, user=users[id])


# @app.route('/delete/<id>')
# def delete_user(id):
#     if id in users:
#         del users[id]
#         save_users()
#     return redirect(url_for('index'))


# if __name__ == '__main__':
#     app.run(debug=True)
