from flask import  Flask
app =Flask(__name__)
@app.route('/')
def home():
    return "hello,flask!"

@app.route('/about')
def about_page():
    return "this is the about page"

app.run(debug=True)