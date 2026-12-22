from flask import Flask

app = Flask(__name__)

@app.route('/')
def welcome():
    return "<h1>Welcome to Flask!</h1><p>Have a nice day!</p>"

if __name__ == '__main__':
    app.run(debug=True)
