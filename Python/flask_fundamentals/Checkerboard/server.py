from flask import Flask, render_template
app = Flask(__name__)

@app.route('/')
def home_board():
    return render_template("index.html", x=8, y=8, color1="white",color2="black")

@app.route('/<int:x>')
def amount_of_x(x):
    return render_template("index.html", x=x, y=8, color1="white",color2="black")

@app.route('/<int:x>/<int:y>')
def x_times_y(x,y):
    return render_template("index.html", x=x, y=y, color1="white",color2="black")

@app.route('/<int:x>/<int:y>/<color1>/<color2>')
def x_times_y_color(x, y, color1, color2):
    return render_template("index.html", x=x, y=y, color1=color1, color2=color2)


if __name__ == "__main__":
    app.run(debug=True)