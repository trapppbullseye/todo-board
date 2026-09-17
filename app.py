from flask import Flask, jsonify, render_template
app = Flask(__name__)
@app.route('/') def index(): return render_template('index.html', name="todo-board", desc="Kanban todo board with drag and drop")
@app.route('/api/health') def health(): return jsonify({"app":"todo-board","status":"ok"})
if __name__ == '__main__': app.run(port=5000)
