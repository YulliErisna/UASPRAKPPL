# 🍳 RecipeHub - Platform Resep Makanan Online

Platform resep makanan online yang modern, elegan, dan responsif. Dibangun dengan Django sebagai backend dan desain pastel aesthetic menggunakan Bootstrap 5 + Bootstrap Icons.

---

## 📸 Tampilan

- **Landing Page** — Hero fullscreen, kategori interaktif, resep populer
- **Daftar Resep** — Grid card + search realtime + filter kategori + pagination
- **Detail Resep** — Layout dua kolom, bahan & langkah step-by-step, resep terkait
- **Dashboard Admin** — Statistik, CRUD resep & kategori, upload gambar

---

## 🛠 Teknologi

| Layer     | Teknologi |
|-----------|-----------|
| Backend   | Django 4.x, Python 3.x |
| Database  | SQLite (default) |
| Frontend  | Bootstrap 5, Bootstrap Icons, Google Fonts |
| Animasi   | AOS (Animate On Scroll), CSS Transitions |
| Notifikasi| SweetAlert2, Django Messages |
| Upload    | Pillow (image processing) |

---

## 🚀 Cara Instalasi & Menjalankan

### 1. Clone / Extract Project
```bash
cd recipehub
```

### 2. Buat Virtual Environment
```bash
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows
```

### 3. Install Dependencies
```bash
pip install django pillow
```

### 4. Migrasi Database
```bash
python manage.py migrate
```

### 5. Seed Data Awal (Opsional)
```bash
python seed_data.py
```
> Membuat akun admin, 6 kategori, dan 8 resep sampel.

### 6. Jalankan Server
```bash
python manage.py runserver
```
Buka: **http://127.0.0.1:8000**

---

## 👤 Akun Admin Default

| Username | Password |
|----------|----------|
| admin    | admin123 |

Login di: `http://127.0.0.1:8000/admin-panel/login/`

---

## 📁 Struktur Folder

```
recipehub/
├── recipehub/              # Konfigurasi project
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── recipes/                # App utama resep
│   ├── models.py           # Model Category & Recipe
│   ├── views.py            # Views public
│   ├── urls.py
│   ├── forms.py
│   └── context_processors.py
├── accounts/               # App admin/auth
│   ├── views.py            # Views admin panel
│   └── urls.py
├── templates/
│   ├── base.html           # Base layout public
│   ├── partials/
│   │   └── footer.html
│   ├── recipes/
│   │   ├── home.html
│   │   ├── recipe_list.html
│   │   └── recipe_detail.html
│   ├── accounts/
│   │   └── login.html
│   └── admin_panel/
│       ├── base_admin.html
│       ├── dashboard.html
│       ├── recipe_list.html
│       ├── recipe_form.html
│       ├── category_list.html
│       └── category_form.html
├── static/
│   ├── css/custom.css
│   └── js/main.js
├── media/                  # Upload gambar resep
├── seed_data.py            # Script data awal
├── requirements.txt
└── README.md
```

---

## ✨ Fitur Utama

### Halaman Public
- ✅ Landing page dengan hero fullscreen
- ✅ Navbar sticky transparan → solid saat scroll
- ✅ Section kategori interaktif dengan Bootstrap Icons
- ✅ Grid resep populer
- ✅ Search realtime dengan AJAX suggestions
- ✅ Filter kategori tanpa reload
- ✅ Pagination daftar resep
- ✅ Detail resep dengan bahan & langkah step-by-step
- ✅ Resep terkait di halaman detail
- ✅ Tombol share resep
- ✅ Footer modern dengan sosial media

### Dashboard Admin
- ✅ Login admin aman (Django Authentication)
- ✅ Dashboard statistik (total resep, kategori, dll)
- ✅ Sidebar responsif dengan Bootstrap Icons
- ✅ CRUD lengkap resep (tambah, edit, hapus, lihat)
- ✅ CRUD lengkap kategori
- ✅ Upload & preview gambar resep
- ✅ Konfirmasi hapus dengan SweetAlert2
- ✅ Toast notification sukses/error
- ✅ Tabel admin modern responsif

### UI/UX
- ✅ Desain pastel aesthetic (cream, peach, warm brown)
- ✅ Animasi AOS pada scroll
- ✅ Hover animation halus pada card
- ✅ Glassmorphism pada elemen tertentu
- ✅ Fully responsive (desktop & mobile)
- ✅ Custom scrollbar pastel
- ✅ Back to top button

---

## 📦 requirements.txt

```
Django>=4.2
Pillow>=10.0
```

---

## 📝 Catatan

- Untuk production, ganti `SECRET_KEY` dan set `DEBUG=False`
- Gambar tersimpan di folder `media/recipes/`
- Semua icon menggunakan Bootstrap Icons (konsisten dan bebas lisensi)

---

*Dibuat untuk Tugas Akhir Mata Kuliah Proyek Perangkat Lunak* 🎓
