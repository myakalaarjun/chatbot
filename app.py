
from flask import Flask, request, render_template_string

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html>
<head>
<title>Simple Chatbot</title>
<style>
body {
    background-color: lightblue;
    text-align: center;
    font-family: Arial;
}

.chat {
    background: white;
    width: 300px;
    margin: 100px auto;
    padding: 20px;
    border-radius: 10px;
}

input {
    padding: 10px;
    width: 180px;
}

button {
    padding: 10px;
    background: blue;
    color: white;
    border: none;
}

#messages {
    margin: 20px;
}

.message {
    overflow-wrap: anywhere;
}
</style>
</head>

<body>

<div class="chat">
<h2>Simple Chatbot</h2>

<div id="messages"></div>

<input type="text" id="msg" placeholder="Enter message">
<button id="send">Send</button>
</div>

<script>
const input = document.getElementById("msg");
const messages = document.getElementById("messages");

function addMessage(sender, text) {
    const line = document.createElement("p");
    line.className = "message";
    line.textContent = sender + ": " + text;
    messages.appendChild(line);
}

async function send() {
    const msg = input.value.trim();
    if (!msg) return;

    const response = await fetch("/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message: msg})
    });
    const data = await response.json();

    addMessage("You", msg);
    addMessage("Bot", data.reply);
    input.value = "";
}

document.getElementById("send").addEventListener("click", send);
input.addEventListener("keydown", event => {
    if (event.key === "Enter") send();
});
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html)

@app.route("/chat", methods=["POST"])
def chat():
    msg = request.json["message"].lower()

    if msg == "hi":
        reply = "Hello!"
    elif msg == "hello":
        reply = "Welcome!"
    elif msg == "bye":
        reply = "Goodbye!"
    else:
        reply = "Sorry, I don't understand."

    return {"reply": reply}

if __name__ == "__main__":
    app.run(debug=True)