
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello World! Docker and Jenkins Pipeline is Working Successfully."

@app.route('/about')
def about():
    return "This is Experiment 10 - CI/CD Pipeline using Jenkins and Docker."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
