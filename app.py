from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>  well done !!  Krushna ka FIRST Flask Website! Day 7 Complete! </h1>'

if __name__ == '__main__':
    app.run(debug=True)
