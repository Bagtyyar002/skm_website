# 🏫 Okuw Mekdebi – School Website + Admin Panel

Full Django website with trilingual (TM/RU/EN) admin panel for a Turkmen educational institution.

---

## ✅ Features
- 🌐 **3 languages**: Turkmen, Russian, English (session-based switcher)
- 🖼 **Logo changeable** from admin
- 📋 **Dynamic menu + submenu** (add/edit/delete from admin)
- 📰 **News management** with categories, images, CKEditor rich text
- 🎬 **Video upload** with thumbnail, HTML5 player
- 📄 **Static pages** (About Us, etc.) with rich text in 3 languages
- 🏷 **Hero banners** manageable from admin
- 🦶 **Footer** fully editable (address, phone, socials, text)
- 🎨 **Green/gold** Turkmen school design
- 📱 **Responsive** mobile layout

---

## 🚀 Quick Setup

### 1. Clone / unzip
```bash
cd school_site
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run migrations
```bash
python manage.py migrate
```

### 5. Create admin user
```bash
python manage.py createsuperuser
```

### 6. Collect static files (production)
```bash
python manage.py collectstatic
```

### 7. Run development server
```bash
python manage.py runserver
```

Open: http://127.0.0.1:8000/
Admin: http://127.0.0.1:8000/admin/

**Demo credentials (if using setup.sh):** `admin` / `Admin1234!`

---

## 🗂 Admin Panel Guide

### Site Settings (`/admin/core/sitesettings/`)
- Upload/change **logo**
- Edit school name in TM/RU/EN
- Phone, email, address
- Year title (header badge)
- Ticker/marquee text in 3 languages
- Footer text in 3 languages
- Social media links (Facebook, Instagram, YouTube, Telegram)

### Menu (`/admin/core/menuitem/`)
- Add top-level menu items (name in TM/RU/EN + URL)
- Add **submenus** inline under each menu item
- Drag-sort with `order` field
- Toggle active/inactive

### Hero Banners (`/admin/core/herobanner/`)
- Upload banner image
- Title + subtitle in 3 languages
- Multiple banners (first active one shown on homepage)

### Pages (`/admin/core/page/`)
- Create/edit static pages (About Us, Rules, etc.)
- Full CKEditor rich text in all 3 languages
- Link in menu via URL: `/page/your-slug/`

### News (`/admin/news/news/`)
- Title, summary, full content (CKEditor) in 3 languages
- Image upload
- Category
- Publish/unpublish

### News Categories (`/admin/news/newscategory/`)

### Videos (`/admin/videos/video/`)
- Upload video file (MP4, WebM, OGV)
- Upload thumbnail image
- Preview video in admin
- Title + description in 3 languages

---

## 🔧 Configuration

### settings.py
```python
SECRET_KEY = 'change-this-in-production'
DEBUG = False  # for production
ALLOWED_HOSTS = ['yourdomain.com']
```

### Production with PostgreSQL
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'school_db',
        'USER': 'school_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
    }
}
```

### Large video uploads
Add to settings.py:
```python
DATA_UPLOAD_MAX_MEMORY_SIZE = 524288000  # 500MB
FILE_UPLOAD_MAX_MEMORY_SIZE = 524288000  # 500MB
```

---

## 📁 Project Structure
```
school_site/
├── manage.py
├── requirements.txt
├── school_site/        # Django config (settings, urls, wsgi)
├── apps/
│   ├── core/           # SiteSettings, MenuItem, HeroBanner, Page
│   ├── news/           # News + NewsCategory
│   └── videos/         # Video
├── templates/          # HTML templates
│   ├── base.html       # Site-wide layout (header/nav/footer)
│   ├── index.html      # Homepage
│   ├── news/
│   └── videos/
└── static/
    └── css/style.css   # Main stylesheet
```

---

## 🌍 Language Switching
Visit `/?lang=tk`, `/?lang=ru`, or `/?lang=en` — or click TM/RU/EN in the top bar.
Language preference is stored in session.

---
Built with Django 4.2 + Jazzmin + CKEditor
