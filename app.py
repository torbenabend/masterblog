from flask import Flask, render_template
import data_storage

app = Flask(__name__)

@app.route('/')
def index():
    blog_entries = data_storage.load_blog_entries()
    return render_template("index.html", blog_entries=blog_entries)


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)