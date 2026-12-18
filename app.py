from flask import Flask, jsonify, request

app = Flask(__name__)

# Notes live in memory for now. They vanish when the app restarts.
# In Week 2 we replace this list with a real database.
notes = []
next_id = 1


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/notes")
def list_notes():
    return jsonify(notes)


@app.post("/notes")
def add_note():
    global next_id
    data = request.get_json(silent=True) or {}
    text = data.get("text", "").strip()
    if not text:
        return jsonify({"error": "text is required"}), 400
    note = {"id": next_id, "text": text}
    next_id += 1
    notes.append(note)
    return jsonify(note), 201

@app.delete("/notes/<int:note_id>")
def delete_note(note_id):
    for note in notes:
        if note["id"] == note_id:
            notes.remove(note)
            return jsonify({
                "message": "Note deleted successfully"
            })

    return jsonify({
        "error": "Note not found"
    }), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
