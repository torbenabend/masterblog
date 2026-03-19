from flask import Flask, render_template, request, redirect, url_for
import data_storage

app = Flask(__name__)

@app.route('/')
def index():
    blog_entries = data_storage.load_blog_entries()
    return render_template("index.html", blog_entries=blog_entries)


@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        author = request.form.get("fauthor")
        title = request.form.get("ftitle")
        content = request.form.get("fcontent")
        data_storage.add_blog_entry(author, title, content)
        return redirect(url_for("index"))
    return render_template('add.html')


@app.route("/delete/<int:post_id>")
def delete(post_id: int):
    data_storage.delete_blog_entry(post_id)
    return redirect(url_for("index"))


@app.route("/update/<int:post_id>", methods=["GET", "POST"])
def update(post_id: int):
    post = data_storage.fetch_entry_by_id(post_id)
    if post is None:
        return "Post not found", 404
    if request.method == "POST":
        author = request.form.get("fauthor")
        title = request.form.get("ftitle")
        content = request.form.get("fcontent")
        data_storage.update_blog_entry(post_id, author, title, content)
        return redirect(url_for("index"))
    return render_template("update.html", post=post)


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
