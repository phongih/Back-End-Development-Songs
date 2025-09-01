from flask import Flask, jsonify, request

app = Flask(__name__)

songs = [
    {"id": 1, "title": "First Light", "artist": "Unknown", "album": "Demo", "year": 2023},
    {"id": 2, "title": "Road Trip", "artist": "Unknown", "album": "Demo", "year": 2024},
]

@app.get("/health")
def health():
    return jsonify({"status": "OK"}), 200

@app.get("/songs")
def get_songs():
    return jsonify(songs), 200

@app.get("/songs/<int:song_id>")
def get_song(song_id):
    for s in songs:
        if s["id"] == song_id:
            return jsonify(s), 200
    return jsonify({"error": "Not found"}), 404

@app.post("/songs")
def create_song():
    data = request.get_json() or {}
    # duplicate check by id
    for s in songs:
        if s["id"] == data.get("id"):
            return jsonify(s), 200
    songs.append(data)
    return jsonify(data), 201

@app.put("/songs/<int:song_id>")
def update_song(song_id):
    data = request.get_json() or {}
    for s in songs:
        if s["id"] == song_id:
            s.update(data)
            return jsonify(s), 200
    return jsonify({"error": "Not found"}), 404

@app.delete("/songs/<int:song_id>")
def delete_song(song_id):
    global songs
    songs = [s for s in songs if s["id"] != song_id]
    return jsonify({"result": "deleted"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
