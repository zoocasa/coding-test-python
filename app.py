from flask import Flask

app = Flask(__name__)

@app.get("/")
def home():
    return 'Default Home'

if __name__ == "__main__":
    app.run(port=8080, debug=True)
