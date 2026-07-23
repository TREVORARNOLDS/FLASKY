from flask import Flask, render_template
import os
from flask_bootstrap import Bootstrap

template_dir = os.path.abspath('./templates')

app = Flask(__name__, template_folder=template_dir)

bootsrap = Bootstrap(app)




@app.route('/')
def index():
    name = 'John Doe'
    return render_template('user.html', name=name)

    
@app.route('/user/<name>')
def user(name):
    return '<h1>Hello, %s!</h1>' % name

if __name__ == '__main__':
    app.run(debug=True)