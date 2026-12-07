from flask import Flask, render_template,redirect,request
app=Flask(__name__)

@app.route('/')
def fill_survey():
    return render_template("survey.html")

@app.route('/result', methods=['POST'])
def result():
    fullname=request.form['fullname']
    location=request.form['location']
    language=request.form['language']
    comment=request.form['comment']

    return render_template("result.html", fullname=fullname, location=location, language=language, comment=comment)


if __name__=="__main__":
    app.run(debug=True)