from flask import Flask,render_template,request,redirect,session
app=Flask(__name__)
app.secret_key="this is my secret key"


@app.route('/')
def refresh(increment = 1):
    if 'count_key' in session:
        session['count_key'] += increment
    else:
        session['count_key']=1

    return render_template("index.html")

@app.route('/clear_session')
def clear_session():
    session.pop('count_key')
    return redirect('/')

@app.route('/add_two')
def add_two( increment = 1):
    if 'count_key' in session:
        session['count_key'] += increment
    else:
        session['count_key']=1

    return redirect('/')

@app.route('/increment_by_n', methods=['POST'])
def increment_by_n():
    increment = int(request.form['incrementN'])
    if 'count_key' in session:
        session['count_key'] += increment-1
    else:
        session['count_key']=1
    
    return redirect('/')


if __name__=="__main__":
    app.run(debug=True)