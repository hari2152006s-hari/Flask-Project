from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        feedback = request.form.get('feedback')

        print(username)
        print(email)
        print(feedback)

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
