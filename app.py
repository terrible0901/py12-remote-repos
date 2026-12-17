from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index ():
    return render_template('index.html')

# コンポーネント
@app.route("/component")
def component ():
    return render_template('component.html')

# レイアウト継承
@app.route("/extends")
def extends ():
    return render_template('extends.html')


if __name__ == '__main__' :
    app.run('0.0.0.0', 80, True)