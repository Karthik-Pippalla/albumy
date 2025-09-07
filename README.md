# Albumy

*Capture and share every wonderful moment.*

> Example application for *[Python Web Development with Flask](https://helloflask.com/en/book/1)* (《[Flask Web 开发实战](https://helloflask.com/book/1)》).

Demo: http://albumy.helloflask.com

![Screenshot](https://helloflask.com/screenshots/albumy.png)

## New: Accessible AI (Alt-Text + Keyword Search)

This fork integrates two ML-powered features:

- Auto alt-text on image upload (stored in `Photo.alt_text`, used in `<img alt="...">`).
- Object/label detection on upload; stored as space-separated keywords in `Photo.keywords_text` and as `Tag`s.
- Keyword search extended: Photo search matches `description` OR `keywords_text`.

Service implementation: `albumy/services/image_ai.py` using Hugging Face Inference API (or replace with Azure/GCP/AWS).

### Environment Variables (.env)

Create a `.env` file (see `.env.example`):

```
HF_API_TOKEN=             # optional but recommended (Hugging Face token)
HF_CAPTION_ENDPOINT=      # optional override
HF_LABELS_ENDPOINT=       # optional override
```

Notes:
- If no token/endpoint is configured, upload still works; alt/labels will be empty.
- Do not commit credentials. `.env` is gitignored.

## Installation

Clone:
```
$ git clone https://github.com/greyli/albumy.git
$ cd albumy
```
Create & activate virtual env then install dependencies:

venv + pip:
```
$ python -m venv env
$ source env/bin/activate
$ pip install -r requirements.txt
```
Pipenv:
```
$ pipenv install --dev
$ pipenv shell
```

## Database Setup

Fresh setup (recommended):
```
$ flask init
$ flask forge   # optional: generate fake data
```

Existing local DB upgrade (adds `alt_text` and `keywords_text` to `photo`):
- Non-destructive migration:
```
$ flask migrate-accessible-ai
```
- Or rebuild (destructive):
```
$ flask initdb --drop
$ flask init
```

## Run
```
$ flask run
# http://127.0.0.1:5000/
```

## Example Usage
- Upload a photo at /upload; the app will attempt to auto-generate alt-text and labels.
- Visit the photo page to see the `<img>` with `alt` filled.
- Search by keyword via the top search bar (e.g., `dog`, `tree`).

## Test Account
- email: `admin@helloflask.com`
- password: `helloflask`

## Replace the ML Provider (optional)
Update `albumy/services/image_ai.py` to call Azure/GCP/AWS vision APIs. Keep return types the same.

## License

This project is licensed under the MIT License (see the
[LICENSE](LICENSE) file for details).
