from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('phome.html')

@app.route('/login')
def login():
    return render_template('plogin.html')

@app.route('/register')
def register():
    return render_template('pregister.html')

@app.route('/journals')
def journals():
    return render_template('pjournals.html')

@app.route('/conferences')
def conferences():
    return render_template('pconferences.html')

@app.route('/news')
def news():
    return render_template('pnews.html')
@app.route('/about')
def about():
    return render_template('pabout.html')

if __name__ == '__main__':
    app.run(debug=False)
