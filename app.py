"""
Flask web application for managing a simple blog.

Provides routes to display, add, update, and delete blog entries.
Uses `data_storage` module to persist data in a JSON file.

Routes:
- /            : Home page listing all blog entries
- /add         : Add a new blog entry (GET and POST)
- /delete/<id> : Delete a blog entry by ID
- /update/<id> : Update an existing blog entry by ID (GET and POST)
"""
from flask import Flask, render_template, request, redirect, url_for
import data_storage

app = Flask(__name__)

@app.route('/')
def index():
    """
    Displays the homepage with a list of all blog entries.

    Retrieves all blog entries from the data storage and renders
    the `index.html` template.

    Returns:
        str: Rendered HTML of the homepage.
    """
    blog_entries = data_storage.load_blog_entries()
    return render_template("index.html", blog_entries=blog_entries)


@app.route('/add', methods=['GET', 'POST'])
def add():
    """
    Handles adding a new blog entry.

    - GET: Renders the `add.html` template with the form.
    - POST: Processes the submitted form data, adds a new blog entry
      via `data_storage`, and redirects to the homepage.

    Form fields expected in POST:
        - fauthor (str): Author name
        - ftitle (str): Blog title
        - fcontent (str): Blog content

    Returns:
        str | Response: Rendered HTML for GET or a redirect response for POST.
    """
    if request.method == 'POST':
        author = request.form.get("fauthor")
        title = request.form.get("ftitle")
        content = request.form.get("fcontent")
        data_storage.add_blog_entry(author, title, content)
        return redirect(url_for("index"))
    return render_template('add.html')


@app.route("/delete/<int:post_id>")
def delete(post_id: int):
    """
    Deletes a blog entry by its ID.

    Args:
        post_id (int): ID of the blog entry to delete.

    Returns:
        Response: Redirects to the homepage after deletion.
    """
    data_storage.delete_blog_entry(post_id)
    return redirect(url_for("index"))


@app.route("/update/<int:post_id>", methods=["GET", "POST"])
def update(post_id: int):
    """
    Handles updating an existing blog entry.

    - GET: Renders the `update.html` template with the current
      blog entry data pre-filled in the form.
    - POST: Processes the submitted form data, updates the blog
      entry via `data_storage`, and redirects to the homepage.

    Args:
        post_id (int): ID of the blog entry to update.

    Form fields expected in POST:
        - fauthor (str): Author name
        - ftitle (str): Blog title
        - fcontent (str): Blog content

    Returns:
        str | Response: Rendered HTML for GET, redirect response for POST,
        or "Post not found" message with 404 status if entry does not exist.
    """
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
    """
    Runs the Flask development server on host 0.0.0.0 and port 5000
    with debug mode enabled.
    """
    app.run(host="0.0.0.0", port=5000, debug=True)
