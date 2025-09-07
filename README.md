# Albumy (Accessible AI fork)

Capture and share every wonderful moment — with built‑in accessibility.

This is a fork of the Albumy demo app that adds ML-powered accessibility and discovery:
- Auto-generate alt-text for images on upload.
- Detect objects/labels and store them as keywords/tags.
- Extend photo search to include detected keywords.

Upstream project: https://github.com/greyli/albumy (from the book “Python Web Development with Flask”).
This fork: https://github.com/Karthik-Pippalla/albumy (branch: `git`).

![Screenshot](https://helloflask.com/screenshots/albumy.png)

## Features (this fork)
- Auto alt-text on upload
  - Stored in `Photo.alt_text`, rendered in all `<img alt="...">` usages.
- Keyword/label detection on upload
  - Stored as a normalized, space-separated string in `Photo.keywords_text` and also attached as `Tag`s.
- Keyword search
  - Photo search matches `description` OR `keywords_text`.
- Safe defaults
  - If no ML credentials are provided, uploads still succeed and fall back to user description/username for `alt`.

Implementation highlights:
- Service module: `albumy/services/image_ai.py` (uses Hugging Face Inference API by default; easily swappable).
- Upload flow integration: `albumy/blueprints/main.py` (calls caption + label detection after saving the image).
- Data model: `albumy/models.py` adds `alt_text` and `keywords_text` to `Photo`.
- Templates: `albumy/templates/**` updated so all images have meaningful `alt` text.
- Config: `albumy/settings.py` reads provider endpoints/tokens from environment.

## Quickstart

1) Clone and switch to the working branch
```
$ git clone https://github.com/Karthik-Pippalla/albumy.git
$ cd albumy
$ git checkout git
```

2) Create a virtual environment and install dependencies
```
$ python -m venv env
$ source env/bin/activate
$ pip install -r requirements.txt
```
(Alternatively: `pipenv install --dev && pipenv shell`)

3) Configure environment (optional but recommended)
- Copy `.env.example` to `.env` and set tokens/endpoints as needed.
```
HF_API_TOKEN=             # optional Hugging Face token
HF_CAPTION_ENDPOINT=      # optional custom endpoint
HF_LABELS_ENDPOINT=       # optional custom endpoint
```
Notes:
- Without credentials, uploads still work; AI fields will be empty and the app uses safe fallbacks for `alt`.
- `.env` is gitignored.

4) Initialize the database
```
$ flask init
# Optional demo data:
$ flask forge
```
Updating an existing local DB (adds `alt_text` and `keywords_text` to `photo`):
```
$ flask migrate-accessible-ai
```
(Or rebuild: `flask initdb --drop && flask init`)

5) Run the app
```
$ flask run
# http://127.0.0.1:5000/
```

## Example usage
- Go to /upload, add a photo; the server will attempt to generate alt-text and labels.
- Open the photo page to see the `<img>` with `alt` populated.
- Try the top search bar with object keywords (e.g., `dog`, `tree`).

## Configuration details
- Provider defaults: Hugging Face Inference API via HTTPS `requests` with sensible timeouts.
- Swapping providers: Update `albumy/services/image_ai.py` to call Azure/GCP/AWS; keep return types the same.
- Dependencies: `requests` is included in `requirements.txt` for API calls.

## Notes and accessibility choices
- Alt-text priority: `photo.alt_text` (AI) → `photo.description` (user) → "Photo by <username>".
- If AI is unavailable, user actions aren’t blocked; uploads complete with fallbacks.
- Templates were audited so avatars and thumbnails also include descriptive `alt` text.

## Test account
- email: `admin@helloflask.com`
- password: `helloflask`

## License
MIT (see [LICENSE](LICENSE)).
