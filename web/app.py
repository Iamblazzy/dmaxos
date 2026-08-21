from flask import Flask, request, jsonify, session, render_template_string
import os
import subprocess
import sys
import importlib.util

app = Flask(__name__)
app.secret_key = os.urandom(32)

BASE_DIR = os.path.expanduser("~/dmaxos")
VAULT_SCRIPT = os.path.join(BASE_DIR, "vault", "vault.py")


def vault_module():
    spec = importlib.util.spec_from_file_location(
        "dmax_vault",
        VAULT_SCRIPT
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def vault_exists():
    return os.path.exists(
        os.path.join(BASE_DIR, "vault", "vault.enc")
    )


def safe_path(path):
    target = os.path.abspath(
        os.path.join(BASE_DIR, path or "")
    )

    if target != BASE_DIR and not target.startswith(BASE_DIR + os.sep):
        raise ValueError("Access denied")

    return target


HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>D-MAX OS</title>

<style>
*{box-sizing:border-box}

body{
    margin:0;
    background:#050505;
    color:#00ffcc;
    font-family:monospace;
    overflow:hidden;
}

.top{
    height:46px;
    border-bottom:1px solid #00ffcc;
    display:flex;
    align-items:center;
    justify-content:space-between;
    padding:0 14px;
}

.logo{
    color:#ff00ff;
    font-weight:bold;
}

.desktop{
    height:calc(100vh - 46px);
    position:relative;
    background:radial-gradient(circle,#102020,#050505 65%);
}

.apps{
    position:absolute;
    top:20px;
    left:15px;
    display:grid;
    gap:14px;
}

.app{
    width:75px;
    text-align:center;
    cursor:pointer;
}

.icon{
    width:55px;
    height:55px;
    margin:auto;
    border:1px solid #00ffcc;
    display:flex;
    align-items:center;
    justify-content:center;
    font-size:20px;
}

.icon:hover{
    background:#00ffcc;
    color:#000;
    box-shadow:0 0 20px #00ffcc;
}

.name{
    font-size:11px;
    margin-top:5px;
}

.center{
    position:absolute;
    top:45%;
    left:50%;
    transform:translate(-50%,-50%);
    text-align:center;
}

.title{
    font-size:44px;
    color:#ff00ff;
    text-shadow:0 0 20px #ff00ff;
}

.window{
    display:none;
    position:absolute;
    top:55px;
    left:50%;
    transform:translateX(-50%);
    width:94%;
    max-width:850px;
    height:78%;
    background:#050505;
    border:1px solid #00ffcc;
    z-index:10;
}

.header{
    height:42px;
    border-bottom:1px solid #00ffcc;
    padding:12px;
    display:flex;
    justify-content:space-between;
}

.close{
    color:#ff4444;
    cursor:pointer;
}

.body{
    height:calc(100% - 42px);
    padding:12px;
    overflow:auto;
}

button{
    background:#050505;
    color:#00ffcc;
    border:1px solid #00ffcc;
    padding:8px 12px;
    margin:4px;
    font-family:monospace;
}

input,textarea{
    width:100%;
    background:#020606;
    color:#00ffcc;
    border:1px solid #174;
    padding:9px;
    font-family:monospace;
}

.file,.note{
    border:1px solid #123;
    padding:10px;
    margin:6px 0;
}

.file:hover{
    border-color:#00ffcc;
}

.note-title{
    color:#ff00ff;
}

#viewer{
    white-space:pre-wrap;
    border:1px solid #164;
    padding:10px;
    margin-top:10px;
}

.error{color:#ff5555}
.success{color:#00ff88}
</style>
</head>

<body>

<div class="top">
    <div class="logo">D-MAX OS</div>
    <div id="clock"></div>
</div>

<div class="desktop">

<div class="apps">

<div class="app" onclick="openWin('terminal')">
<div class="icon">⌨</div>
<div class="name">Terminal</div>
</div>

<div class="app" onclick="openWin('files')">
<div class="icon">📁</div>
<div class="name">Files</div>
</div>

<div class="app" onclick="openWin('vault')">
<div class="icon">🔐</div>
<div class="name">Vault</div>
</div>

</div>

<div class="center">
<div class="title">D-MAX</div>
<div>CYBER DESKTOP</div>
</div>


<div class="window" id="terminal">

<div class="header">
TERMINAL
<span class="close" onclick="closeWin('terminal')">✕</span>
</div>

<div class="body">

<pre id="terminalOut">D-MAX TERMINAL
Type "help"</pre>

D-MAX&gt;
<input id="terminalInput"
onkeydown="terminal(event)"
autocomplete="off">

</div>
</div>


<div class="window" id="files">

<div class="header">
FILE MANAGER
<span class="close" onclick="closeWin('files')">✕</span>
</div>

<div class="body">

<div id="path"></div>

<button onclick="up()">⬆ Up</button>
<button onclick="loadFiles(current)">↻ Refresh</button>

<div id="filesList"></div>

<pre id="viewer"></pre>

</div>
</div>


<div class="window" id="vault">

<div class="header">
SECURE VAULT
<span class="close" onclick="closeWin('vault')">✕</span>
</div>

<div class="body" id="vaultBody">
Loading...
</div>

</div>

</div>


<script>

let current = "";

function openWin(id){
    document.getElementById(id).style.display = "block";

    if(id === "files"){
        loadFiles("");
    }

    if(id === "vault"){
        vaultStatus();
    }
}

function closeWin(id){
    document.getElementById(id).style.display = "none";
}

function clock(){
    document.getElementById("clock").textContent =
        new Date().toLocaleTimeString();
}

setInterval(clock,1000);
clock();


async function terminal(e){

    if(e.key !== "Enter") return;

    const input = document.getElementById("terminalInput");
    const out = document.getElementById("terminalOut");

    const command = input.value.trim();

    if(!command) return;

    const r = await fetch("/api/terminal",{
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({command})
    });

    const data = await r.json();

    out.textContent +=
        "\\nD-MAX> " + command +
        "\\n" + data.output;

    input.value = "";
}


async function loadFiles(path){

    current = path;

    const r = await fetch(
        "/api/files?path=" +
        encodeURIComponent(path)
    );

    const data = await r.json();

    document.getElementById("path").textContent =
        "D-MAX:/" + path;

    const box = document.getElementById("filesList");

    box.innerHTML = "";

    if(data.error){
        box.innerHTML =
            '<div class="error">' +
            data.error +
            '</div>';
        return;
    }

    data.items.forEach(item => {

        const div = document.createElement("div");
        div.className = "file";

        if(item.type === "folder"){

            div.textContent = "📁 " + item.name;

            div.onclick = () => {

                const next =
                    current
                    ? current + "/" + item.name
                    : item.name;

                loadFiles(next);
            };

        }else{

            div.textContent = "📄 " + item.name;

            div.onclick = () =>
                openFile(item.name);
        }

        box.appendChild(div);
    });
}


function up(){

    if(!current) return;

    const parts = current.split("/");
    parts.pop();

    loadFiles(parts.join("/"));
}


async function openFile(name){

    const path =
        current
        ? current + "/" + name
        : name;

    const r = await fetch(
        "/api/file?path=" +
        encodeURIComponent(path)
    );

    const data = await r.json();

    document.getElementById("viewer").textContent =
        data.error || data.content || "";
}


async function vaultStatus(){

    const r = await fetch("/api/vault/status");
    const data = await r.json();

    if(data.unlocked){
        showNotes();
        return;
    }

    document.getElementById("vaultBody").innerHTML = `
        <h3>🔐 VAULT LOCKED</h3>

        <input id="password"
               type="password"
               placeholder="Master password">

        <br>

        <button onclick="unlock()">
            UNLOCK
        </button>

        <div id="vaultMsg"></div>
    `;
}


async function unlock(){

    const password =
        document.getElementById("password").value;

    const r = await fetch("/api/vault/unlock",{
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({password})
    });

    const data = await r.json();

    if(!data.success){

        document.getElementById("vaultMsg").textContent =
            data.error;

        return;
    }

    showNotes();
}


async function showNotes(){

    const r = await fetch("/api/vault/notes");
    const data = await r.json();

    if(!data.unlocked){
        vaultStatus();
        return;
    }

    let html = `
        <button onclick="newNote()">📝 New Note</button>
        <button onclick="lockVault()">🔒 Lock</button>
        <hr>
    `;

    if(data.notes.length === 0){

        html += "<p>Vault is empty.</p>";

    }else{

        data.notes.forEach(note => {

            html += `
                <div class="note">
                    <div class="note-title">
                        🔐 ${escapeHtml(note)}
                    </div>

                    <button onclick='viewNote(${JSON.stringify(note)})'>
                        👁 View
                    </button>

                    <button onclick='deleteNote(${JSON.stringify(note)})'>
                        🗑 Delete
                    </button>
                </div>
            `;
        });
    }

    document.getElementById("vaultBody").innerHTML = html;
}


async function newNote(){

    const title = prompt("Note title:");

    if(!title) return;

    const content = prompt("Note content:");

    if(content === null) return;

    const r = await fetch("/api/vault/note",{
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({title,content})
    });

    const data = await r.json();

    if(!data.success){
        alert(data.error);
        return;
    }

    showNotes();
}


async function viewNote(title){

    const r = await fetch(
        "/api/vault/note?title=" +
        encodeURIComponent(title)
    );

    const data = await r.json();

    if(!data.success){
        alert(data.error);
        return;
    }

    alert(
        "🔐 " + title +
        "\\n\\n" +
        data.content
    );
}


async function deleteNote(title){

    if(!confirm("Delete '" + title + "'?"))
        return;

    const r = await fetch("/api/vault/note",{
        method:"DELETE",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({title})
    });

    const data = await r.json();

    if(!data.success){
        alert(data.error);
        return;
    }

    showNotes();
}


async function lockVault(){

    await fetch("/api/vault/lock",{
        method:"POST"
    });

    vaultStatus();
}


function escapeHtml(text){

    return String(text)
        .replaceAll("&","&amp;")
        .replaceAll("<","&lt;")
        .replaceAll(">","&gt;")
        .replaceAll('"',"&quot;")
        .replaceAll("'","&#039;");
}

</script>

</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(HTML)


ALLOWED_COMMANDS = {
    "pwd":["pwd"],
    "ls":["ls","-la"],
    "date":["date"],
    "whoami":["whoami"],
    "uname":["uname","-a"],
    "python --version":[sys.executable,"--version"],
    "termux-info":["termux-info"]
}


@app.route("/api/terminal", methods=["POST"])
def terminal_api():

    data = request.get_json(silent=True) or {}
    command = data.get("command","").strip()

    if command == "help":
        return jsonify({
            "output":
"""help
pwd
ls
date
whoami
uname
python --version
termux-info
clear"""
        })

    if command not in ALLOWED_COMMANDS:
        return jsonify({
            "output":"Command blocked. Type help."
        })

    try:

        result = subprocess.run(
            ALLOWED_COMMANDS[command],
            capture_output=True,
            text=True,
            timeout=5
        )

        return jsonify({
            "output":
                (result.stdout + result.stderr).strip()
        })

    except Exception as e:

        return jsonify({
            "output":"Error: " + str(e)
        })


@app.route("/api/files")
def files_api():

    try:

        path = request.args.get("path","")
        folder = safe_path(path)

        if not os.path.isdir(folder):
            return jsonify({
                "error":"Folder not found"
            })

        items = []

        for name in sorted(os.listdir(folder)):

            full = os.path.join(folder,name)

            items.append({
                "name":name,
                "type":
                    "folder"
                    if os.path.isdir(full)
                    else "file"
            })

        return jsonify({
            "items":items
        })

    except Exception as e:

        return jsonify({
            "error":str(e)
        })


@app.route("/api/file")
def file_api():

    try:

        path = request.args.get("path","")
        file = safe_path(path)

        if not os.path.isfile(file):
            return jsonify({
                "error":"File not found"
            })

        if os.path.getsize(file) > 500000:
            return jsonify({
                "error":"File too large"
            })

        with open(
            file,
            "r",
            encoding="utf-8",
            errors="replace"
        ) as f:
            content = f.read()

        return jsonify({
            "content":content
        })

    except Exception as e:

        return jsonify({
            "error":str(e)
        })


@app.route("/api/vault/status")
def vault_status():

    return jsonify({
        "exists":vault_exists(),
        "unlocked":
            "vault_password" in session
    })


@app.route("/api/vault/unlock", methods=["POST"])
def vault_unlock():

    data = request.get_json(silent=True) or {}
    password = data.get("password","")

    if not password:
        return jsonify({
            "success":False,
            "error":"Password required."
        })

    if not vault_exists():
        return jsonify({
            "success":False,
            "error":"Vault not created."
        })

    try:

        vault = vault_module()
        vault.load_vault(password)

        session["vault_password"] = password

        return jsonify({
            "success":True
        })

    except Exception:

        session.pop("vault_password",None)

        return jsonify({
            "success":False,
            "error":"Wrong password."
        })


@app.route("/api/vault/notes")
def vault_notes():

    password = session.get("vault_password")

    if not password:
        return jsonify({
            "unlocked":False
        })

    try:

        vault = vault_module()
        notes = vault.load_vault(password)

        return jsonify({
            "unlocked":True,
            "notes":list(notes.keys())
        })

    except Exception:

        session.pop("vault_password",None)

        return jsonify({
            "unlocked":False
        })


@app.route("/api/vault/note", methods=["POST"])
def create_note():

    password = session.get("vault_password")

    if not password:
        return jsonify({
            "success":False,
            "error":"Vault locked."
        })

    data = request.get_json(silent=True) or {}

    title = str(data.get("title","")).strip()
    content = str(data.get("content",""))

    if not title:
        return jsonify({
            "success":False,
            "error":"Title required."
        })

    try:

        vault = vault_module()
        notes = vault.load_vault(password)

        notes[title] = content

        vault.save_vault(
            notes,
            password
        )

        return jsonify({
            "success":True
        })

    except Exception as e:

        return jsonify({
            "success":False,
            "error":str(e)
        })


@app.route("/api/vault/note")
def view_note():

    password = session.get("vault_password")
    title = request.args.get("title","")

    if not password:
        return jsonify({
            "success":False,
            "error":"Vault locked."
        })

    try:

        vault = vault_module()
        notes = vault.load_vault(password)

        if title not in notes:
            return jsonify({
                "success":False,
                "error":"Note not found."
            })

        return jsonify({
            "success":True,
            "content":notes[title]
        })

    except Exception as e:

        return jsonify({
            "success":False,
            "error":str(e)
        })


@app.route("/api/vault/note", methods=["DELETE"])
def delete_note():

    password = session.get("vault_password")

    if not password:
        return jsonify({
            "success":False,
            "error":"Vault locked."
        })

    data = request.get_json(silent=True) or {}
    title = str(data.get("title",""))

    try:

        vault = vault_module()
        notes = vault.load_vault(password)

        if title not in notes:
            return jsonify({
                "success":False,
                "error":"Note not found."
            })

        del notes[title]

        vault.save_vault(
            notes,
            password
        )

        return jsonify({
            "success":True
        })

    except Exception as e:

        return jsonify({
            "success":False,
            "error":str(e)
        })


@app.route("/api/vault/lock", methods=["POST"])
def lock():

    session.pop("vault_password",None)

    return jsonify({
        "success":True
    })


if __name__ == "__main__":

    print("D-MAX OS starting...")
    print("http://127.0.0.1:8080")

    app.run(
        host="127.0.0.1",
        port=8080,
        debug=False
    )

# ==============================
# D-MAX FILE MANAGER V2 API
# ==============================

@app.route("/api/folder/create", methods=["POST"])
def create_folder():

    data = request.get_json(silent=True) or {}

    path = data.get("path", "")
    name = str(data.get("name", "")).strip()

    if not name or "/" in name or "\\" in name:
        return jsonify({
            "success": False,
            "error": "Invalid folder name"
        })

    try:

        parent = safe_path(path)
        target = os.path.join(parent, name)

        if os.path.exists(target):
            return jsonify({
                "success": False,
                "error": "Already exists"
            })

        os.mkdir(target)

        return jsonify({
            "success": True
        })

    except Exception as e:

        return jsonify({
            "success": False,
            "error": str(e)
        })


@app.route("/api/file/create", methods=["POST"])
def create_file():

    data = request.get_json(silent=True) or {}

    path = data.get("path", "")
    name = str(data.get("name", "")).strip()
    content = str(data.get("content", ""))

    if not name or "/" in name or "\\" in name:
        return jsonify({
            "success": False,
            "error": "Invalid filename"
        })

    try:

        parent = safe_path(path)
        target = os.path.join(parent, name)

        if os.path.exists(target):
            return jsonify({
                "success": False,
                "error": "Already exists"
            })

        with open(
            target,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(content)

        return jsonify({
            "success": True
        })

    except Exception as e:

        return jsonify({
            "success": False,
            "error": str(e)
        })


@app.route("/api/item/rename", methods=["POST"])
def rename_item():

    data = request.get_json(silent=True) or {}

    path = data.get("path", "")
    old_name = str(data.get("old_name", "")).strip()
    new_name = str(data.get("new_name", "")).strip()

    if (
        not old_name
        or not new_name
        or "/" in new_name
        or "\\" in new_name
    ):
        return jsonify({
            "success": False,
            "error": "Invalid name"
        })

    try:

        parent = safe_path(path)

        old_path = os.path.join(
            parent,
            old_name
        )

        new_path = os.path.join(
            parent,
            new_name
        )

        if not os.path.exists(old_path):
            return jsonify({
                "success": False,
                "error": "Item not found"
            })

        if os.path.exists(new_path):
            return jsonify({
                "success": False,
            "error": "Target already exists"
            })

        os.rename(
            old_path,
            new_path
        )

        return jsonify({
            "success": True
        })

    except Exception as e:

        return jsonify({
            "success": False,
            "error": str(e)
        })


@app.route("/api/item/delete", methods=["POST"])
def delete_item():

    data = request.get_json(silent=True) or {}

    path = data.get("path", "")
    name = str(data.get("name", "")).strip()

    try:

        parent = safe_path(path)

        target = os.path.join(
            parent,
            name
        )

        if not os.path.exists(target):
            return jsonify({
                "success": False,
                "error": "Item not found"
            })

        if os.path.isdir(target):

            # Only delete empty folders.
            os.rmdir(target)

        else:

            os.remove(target)

        return jsonify({
            "success": True
        })

    except OSError:

        return jsonify({
            "success": False,
            "error":
                "Folder is not empty or cannot be deleted"
        })

    except Exception as e:

        return jsonify({
            "success": False,
            "error": str(e)
        })

