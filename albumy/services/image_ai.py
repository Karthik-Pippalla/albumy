
import os
import logging
from typing import List, Optional, Tuple

import requests


def _hf_headers() -> dict:
    token = os.getenv("HF_API_TOKEN")
    headers = {"Accept": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def generate_caption(image_bytes: bytes) -> Optional[str]:
    """
    Generate alt text using a public captioning model via HF Inference API.
    Returns a concise sentence or None on failure.
    """
    endpoint = os.getenv(
        "HF_CAPTION_ENDPOINT",
        "https://api-inference.huggingface.co/models/nlpconnect/vit-gpt2-image-captioning",
    )
    try:
        resp = requests.post(endpoint, headers=_hf_headers(), data=image_bytes, timeout=20)
        resp.raise_for_status()
        data = resp.json()
        if isinstance(data, list) and data:
            text = data[0].get("generated_text") or data[0].get("caption")
            if text:
                text = " ".join(text.strip().split())
                return text[:180]
        logging.warning("Caption API returned unexpected payload: %s", data)
    except Exception as e:
        logging.exception("Caption generation failed: %s", e)
    return None


def detect_labels(image_bytes: bytes, top_k: int = 10) -> List[Tuple[str, float]]:
    """
    Detect objects/labels for keywords using a zero-shot image classification endpoint,
    or a general tagging model. Returns list of (label, score).
    """
    endpoint = os.getenv(
        "HF_LABELS_ENDPOINT",
        "https://api-inference.huggingface.co/models/google/vit-base-patch16-224",
    )
    try:
        resp = requests.post(endpoint, headers=_hf_headers(), data=image_bytes, timeout=20)
        resp.raise_for_status()
        data = resp.json()
        labels = []
        if isinstance(data, list):
            for item in data[:top_k]:
                label = item.get("label")
                score = item.get("score")
                if label:
                    labels.append((label.lower().replace(",", " ").strip(), float(score or 0)))
        else:
            logging.warning("Labels API returned unexpected payload: %s", data)
        return labels
    except Exception as e:
        logging.exception("Label detection failed: %s", e)
    return []
