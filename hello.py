from flask import Flask, render_template, session, redirect, url_for, flash
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField 
from wtforms.validators import DataRequired 
import os
from flask_bootstrap import Bootstrap

template_dir = os.path.abspath('./templates')

app = Flask(__name__, template_folder=template_dir)
app.config['SECRET_KEY'] = 'hard to guess string'

bootsrap = Bootstrap(app)

class NameForm(FlaskForm):
    name = StringField('What is your name?', validators=[DataRequired()])
    submit = SubmitField('Submit')


@app.route('/', methods=['GET', 'POST'])
def index():
    name = None
    form = NameForm()
    if form.validate_on_submit():
        old_name = session.get('name')
        if old_name is not None and old_name != form.name.data:
            flash('Looks like you have changes your name')
        session['name'] = form.name.data    
        return redirect(url_for('index'))
    return render_template('user.html', form=form, name=session.get('name'))

    
@app.route('/user/<name>')
def user(name):
    return '<h1>Hello, %s!</h1>' % name

if __name__ == '__main__':
    app.run(debug=True)