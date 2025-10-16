# 🔥 Sales Lead Scoring App 

Aplikasi **Lead Scoring sederhana namun elegan**, dibuat menggunakan **Python Flask + Bootstrap 5 + Chart.js**.  

---

## 🧠 Fitur Utama
- ✅ **Upload file CSV/XLSX** berisi data leads  
- 🧮 **Skoring otomatis (0–100)** dengan algoritma berbobot sederhana  
- 🏷️ **Klasifikasi otomatis:**  
  - Hot ≥ 70  
  - Warm 40–69  
  - Cold < 40  
- 📊 **Dashboard interaktif:**
  - KPI cards (Hot, Warm, Cold, Avg Score)
  - Distribusi skor dengan Chart.js
  - Tabel top leads dengan badge status berwarna  
- 💾 **Download hasil scoring (CSV)**
- 💎 UI modern (tema putih, drag & drop upload box, navbar glassy)

---

## 🧩 Algoritma Skoring (Heuristik Berbobot)

```python
score = (
    email_open_rate * 20 +
    email_click_rate * 35 +
    min(visits_7d, 10) * 3 +
    visited_pricing * 15 +
    requested_demo * 25 -
    min(last_interaction_days, 30) * 0.8
)
````

**Labeling**

```python
if score >= 70: label = "Hot"
elif score >= 40: label = "Warm"
else: label = "Cold"
```

---

## ⚙️ Instalasi & Menjalankan


```bash
# 1. Clone repositori
git clone https://github.com/yourusername/lead-scoring-flask.git
cd lead-scoring-flask

# 2. Buat virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Jalankan aplikasi
python app.py
```

Buka di browser: [http://localhost:5000](http://localhost:5000)


## 🧾 Format Data Leads (CSV)

Minimal kolom:

```
lead_id,email_open_rate,email_click_rate,visits_7d,visited_pricing,requested_demo,last_interaction_days
A001,0.55,0.12,5,1,0,3
A002,0.10,0.02,1,0,0,14
A003,0.80,0.30,8,1,1,1
```

---

## 🖼️ Tampilan Aplikasi

### 🏠 Halaman Upload

Form upload bergaya drag & drop dengan kotak besar dan indikator file.

![Upload Page](./screenshoot/dashboard.png)

---

### 📊 Dashboard Hasil Skoring

Menampilkan ringkasan KPI, distribusi skor, dan tabel top leads interaktif.

![Results Dashboard](./screenshoot/result.png)


## 🧰 Teknologi

| Komponen        | Teknologi                 |
| --------------- | ------------------------- |
| Backend         | Flask 3.0                 |
| Frontend        | Bootstrap 5.3, Chart.js 4 |
| Bahasa          | Python 3                  |
| Template Engine | Jinja2                    |
| Data Processing | Pandas                    |
