# Agentic Campus
Prototype akademik UIN SGD Bandung, Flask + fine-tuned IndoBERT. Bukan layanan resmi kampus.

## Windows / VS Code
1. Extract ZIP dan buka folder Agentic-Campus.
2. Extract isi indobert_model.zip ke folder model/ (config.json, model.safetensors, tokenizer files).
3. Jalankan terminal PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install torch --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Buka http://127.0.0.1:5000. Model dimuat pada pertanyaan pertama. Tidak ada prediksi palsu jika model belum tersedia. Riwayat disimpan lokal di browser; model memproses setiap pertanyaan secara independen. Threshold 0.65 adalah nilai awal, bukan jaminan akurasi. Dataset sintetis dan informasi kampus perlu diperiksa kembali. Aset gambar asli dipakai dengan CSS blend, bukan PNG transparan. Model terlatih tidak disertakan.
