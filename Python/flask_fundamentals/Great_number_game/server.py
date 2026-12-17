from flask import Flask, render_template, redirect, session, request
import random

app = Flask(__name__)
app.secret_key = "this is my secret key"


@app.route('/')
def home():
    if 'number' not in session:
        session['number'] = random.randint(1, 100)
    return render_template("index.html")


@app.route('/guess', methods=['POST'])
def guess():

    gnumber = int(request.form['guess_number'])
    
    secret = session['number']
    print(secret)
    if gnumber > secret:
        return render_template("index.html", message="Too High!", color="red")
    elif gnumber < secret:
        return render_template("index.html", message="Too Low!", color="red")
    else:
        return render_template("index.html", message=f"{secret} was the number!", color="green", won=True)


@app.route('/restart')
def restart():
    session.pop('number', None)
    return redirect('/')


if __name__ == "__main__":
    app.run(debug=True)