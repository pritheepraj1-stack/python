import http.server
import webbrowser
import json
import datetime
import threading

PORT = 8000

# Webpage design
HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Python Advanced Dashboard</title>

<meta name="viewport" content="width=device-width, initial-scale=1">

<style>
body {
    font-family: Arial;
    background: #101827;
    color: white;
    text-align: center;
    margin: 0;
    padding: 20px;
    transition: 0.3s;
}

header {
    padding: 20px;
    background: #1e293b;
    border-radius: 15px;
}

.container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 20px;
    margin-top: 25px;
}

.card {
    background: #1e293b;
    padding: 25px;
    border-radius: 15px;
}

button {
    padding: 10px 16px;
    margin: 5px;
    border: none;
    border-radius: 8px;
    background: #2563eb;
    color: white;
    cursor: pointer;
}

input, select {
    padding: 10px;
    margin: 5px;
    border-radius: 7px;
    border: none;
    max-width: 90%;
}

.light {
    background: #e2e8f0;
    color: #111827;
}

.light .card,
.light header {
    background: white;
}

li {
    margin: 10px;
    text-align: left;
    overflow-wrap: anywhere;
}

#clock {
    font-size: 30px;
    font-weight: bold;
}
</style>
</head>

<body>

<header>
    <h1>PYTHON POWER DASHBOARD</h1>
    <p>My First Advanced Web Application</p>
    <div id="clock">Loading...</div>
    <button onclick="changeTheme()">Change Theme</button>
</header>

<div class="container">

    <div class="card">
        <h2>Counter</h2>
        <h1 id="count">0</h1>
        <button onclick="increase()">Increase</button>
        <button onclick="reset()">Reset</button>
    </div>

    <div class="card">
        <h2>Calculator</h2>
        <input type="number" id="n1" placeholder="First number">
        <input type="number" id="n2" placeholder="Second number">

        <select id="operation">
            <option value="+">Addition (+)</option>
            <option value="-">Subtraction (-)</option>
            <option value="*">Multiplication (*)</option>
            <option value="/">Division (/)</option>
        </select>

        <br>
        <button onclick="calculate()">Calculate</button>
        <h3 id="answer">Answer: 0</h3>
    </div>

    <div class="card">
        <h2>To-Do List</h2>
        <input id="task" placeholder="Enter a task">
        <button onclick="addTask()">Add Task</button>
        <ul id="tasks"></ul>
    </div>

    <div class="card">
        <h2>Python Server</h2>
        <h3 id="status">Checking...</h3>
        <p id="serverTime">Waiting for server...</p>
        <button onclick="checkServer()">Check Server</button>
    </div>

</div>

<script>

let count = 0;

function increase() {
    count++;
    document.getElementById("count").innerText = count;
}

function reset() {
    count = 0;
    document.getElementById("count").innerText = count;
}

function calculate() {
    let a = Number(document.getElementById("n1").value);
    let b = Number(document.getElementById("n2").value);
    let op = document.getElementById("operation").value;
    let result;

    if (op == "+") result = a + b;
    else if (op == "-") result = a - b;
    else if (op == "*") result = a * b;
    else if (op == "/") {
        result = b == 0 ? "Cannot divide by zero" : a / b;
    }

    document.getElementById("answer").innerText =
        "Answer: " + result;
}

function changeTheme() {
    document.body.classList.toggle("light");
}

function updateClock() {
    document.getElementById("clock").innerText =
        new Date().toLocaleTimeString();
}

setInterval(updateClock, 1000);
updateClock();

// Save tasks in browser storage

let savedTasks = JSON.parse(
    localStorage.getItem("myTasks") || "[]"
);

function displayTasks() {
    let list = document.getElementById("tasks");
    list.innerHTML = "";

    savedTasks.forEach((task, index) => {
        let item = document.createElement("li");
        let span = document.createElement("span");
        span.textContent = task + " ";

        let button = document.createElement("button");
        button.textContent = "Delete";

        button.onclick = function() {
            savedTasks.splice(index, 1);
            saveTasks();
        };

        item.appendChild(span);
        item.appendChild(button);
        list.appendChild(item);
    });
}

function addTask() {
    let input = document.getElementById("task");
    let value = input.value.trim();

    if (value === "") {
        alert("Enter a task first!");
        return;
    }

    savedTasks.push(value);
    input.value = "";
    saveTasks();
}

function saveTasks() {
    localStorage.setItem(
        "myTasks",
        JSON.stringify(savedTasks)
    );
    displayTasks();
}

displayTasks();

// Get live information from Python

async function checkServer() {
    try {
        let response = await fetch("/api/time");
        if (!response.ok) {
            throw new Error("Server error");
        }

        let data = await response.json();

        document.getElementById("status").innerText =
            "ONLINE";

        document.getElementById("serverTime").innerText =
            "Python Time: " + data.time;

    } catch (error) {
        document.getElementById("status").innerText =
            "OFFLINE";
    }
}

checkServer();
setInterval(checkServer, 5000);

</script>

</body>
</html>
"""


# Python server handler
class MyHandler(http.server.BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/":

            content = HTML.encode("utf-8")

            self.send_response(200)
            self.send_header(
                "Content-Type", "text/html; charset=utf-8"
            )
            self.send_header(
                "Content-Length", str(len(content))
            )
            self.end_headers()
            self.wfile.write(content)

        elif self.path == "/api/time":

            data = {
                "time": datetime.datetime.now().strftime(
                    "%d-%m-%Y %H:%M:%S"
                )
            }

            content = json.dumps(data).encode("utf-8")

            self.send_response(200)
            self.send_header(
                "Content-Type", "application/json"
            )
            self.send_header(
                "Content-Length", str(len(content))
            )
            self.end_headers()
            self.wfile.write(content)

        else:
            self.send_error(404, "Page not found")


# Create server
server = http.server.ThreadingHTTPServer(
    ("127.0.0.1", PORT),
    MyHandler
)

print("Python Advanced Web Server Started!")
print("Opening browser...")

# Open webpage after server starts
threading.Timer(
    1,
    lambda: webbrowser.open(
        "http://127.0.0.1:8000"
    )
).start()

print("Website: http://127.0.0.1:8000")
print("Press Ctrl+C to stop the server.")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("Server stopped.")
finally:
    server.server_close()
