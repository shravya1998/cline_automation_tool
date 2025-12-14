from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    repo_url = None
    if request.method == 'POST':
        repo_url = request.form.get('repo_url')
        print(f"Received repo URL: {repo_url}")
        return render_template('index.html', repo_url=repo_url)
    return render_template('index.html', repo_url=repo_url)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
