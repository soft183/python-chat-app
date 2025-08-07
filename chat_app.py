from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

# Store messages as list of dicts with id, name, text
messages = []
message_id = 1

# Home page – show all messages and form
@app.route('/')
def index():
    return render_template_string('''
        <h2>🗨️ Simple Chat App</h2>
        <form method="POST" action="/send">
            Name: <input name="name" required>
            <br>
            Message: <input name="message" required>
            <br>
            <button type="submit">Send</button>
        </form>
        <hr>
        {% for msg in messages %}
            <p><b>[{{ msg.name }}]</b>: {{ msg.text }} 
            <a href="/edit/{{ msg.id }}">✏️ Edit</a></p>
        {% endfor %}
    ''', messages=messages)

# Send message
@app.route('/send', methods=['POST'])
def send():
    global message_id
    name = request.form['name']
    message = request.form['message']
    messages.append({'id': message_id, 'name': name, 'text': message})
    message_id += 1
    return redirect('/')

# Edit message form
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    msg = next((m for m in messages if m['id'] == id), None)
    if not msg:
        return "Message not found", 404

    if request.method == 'POST':
        msg['text'] = request.form['message']
        return redirect('/')

    return render_template_string('''
        <h2>Edit Message</h2>
        <form method="POST">
            <p><b>Name:</b> {{ msg.name }}</p>
            Message: <input name="message" value="{{ msg.text }}" required>
            <br><br>
            <button type="submit">Save</button>
        </form>
        <br>
        <a href="/">⬅️ Back to chat</a>
    ''', msg=msg)

if __name__ == '__main__':
    app.run(debug=True)
