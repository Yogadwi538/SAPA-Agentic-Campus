import json
import re
import unicodedata
from pathlib import Path
from functools import lru_cache
from threading import Lock

ROOT = Path(__file__).resolve().parent
KB = json.loads((ROOT / 'dataset/knowledge_base.json').read_text(encoding='utf-8'))
LOCK = Lock()
THRESHOLD = 0.65

@lru_cache(maxsize=1)
def load_model():
    path = ROOT / 'model'
    if not (path / 'config.json').exists():
        raise FileNotFoundError('Masukkan hasil training ke folder model terlebih dahulu.')
    import torch
    from transformers import AutoTokenizer, AutoModelForSequenceClassification
    tokenizer = AutoTokenizer.from_pretrained(path, local_files_only=True)
    model = AutoModelForSequenceClassification.from_pretrained(path, local_files_only=True).to('cpu').eval()
    if set(model.config.id2label.values()) != set(KB):
        raise ValueError('Label model tidak cocok dengan knowledge base.')
    return torch, tokenizer, model

def answer(question):
    text = re.sub(r'\s+', ' ', unicodedata.normalize('NFKC', question)).strip()
    with LOCK:
        torch, tokenizer, model = load_model()
        inputs = tokenizer(text, return_tensors='pt', truncation=True, max_length=128)
        with torch.inference_mode():
            probs = model(**inputs).logits.softmax(dim=-1)
            score, idx = probs.max(dim=-1)
    confidence = score.item()
    intent = model.config.id2label[idx.item()]
    if confidence < THRESHOLD:
        return dict(answer='Maaf, saya belum memahami pertanyaanmu. Bisa dijelaskan lebih spesifik?', intent='fallback', confidence=confidence, source=None)
    data = KB[intent]
    return dict(answer=data['answer'], intent=intent, confidence=confidence, source=data.get('source'))
