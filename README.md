
# Back-End-Development-Songs

Flask microservice for Songs (IBM Coursera). Endpoints:

- `GET /health` -> `{"status":"OK"}`
- `GET /songs` -> list songs
- `GET /songs/<id>` -> song by id
- `POST /songs` -> create (id duplicate returns existing, 200)
- `PUT /songs/<id>` -> update fields
- `DELETE /songs/<id>` -> delete

## Run
```bash
pip install -r requirements.txt
python app.py
```

## Quick curl (for screenshots)
```bash
curl -i http://127.0.0.1:5001/health
curl -i http://127.0.0.1:5001/songs
curl -i http://127.0.0.1:5001/songs/1
```
