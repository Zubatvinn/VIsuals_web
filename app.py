from flask import Flask, request, render_template, jsonify

app = Flask(__name__, template_folder='myapp/templates')

@app.route('/')
def main_page():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, host ='localhost', port=5000)