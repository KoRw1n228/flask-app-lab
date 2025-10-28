# From module flask import class Flask
from flask import Flask 

# Construct an instance of Flask class for our webapp
app = Flask(__name__) 

# URL / to be handled by main() route handler
@app.route('/') 
def main():
    return 'Hello, world!'

if __name__ == '__main__':
    # Launch built-in web server and run this Flask webapp
    app.run(debug=True)