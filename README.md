# BuildMat.com - Building Materials Marketplace

A professional building materials marketplace website built with Django.

## 🏗️ Phase 1 - Static Frontend (Current)

This is the first phase of the BuildMat.com project, featuring a complete, responsive static frontend design.

### ✨ Features
- **Modern, Professional Design** - Warm earthy color scheme (cream background, brown accents)
- **Fully Responsive** - Works perfectly on mobile, tablet, and desktop
- **Interactive Elements** - Smooth animations, hover effects, and transitions
- **Complete Sections**:
  - Sticky navigation header with hamburger menu
  - Hero slider with auto-play and manual controls
  - Categories grid (10 building material categories)
  - Featured products (12 sample products)
  - Why Choose Us feature cards
  - Featured suppliers
  - Animated statistics
  - Testimonials
  - CTA section
  - Newsletter signup
  - About preview
  - Contact form
  - Comprehensive footer

### 🛠️ Tech Stack
- **Django** - Web framework
- **HTML5** - Structure
- **CSS3** - Styling (custom, no Bootstrap)
- **JavaScript** - Interactivity
- **Font Awesome** - Icons

### 🚀 Getting Started

#### 1. Activate Virtual Environment
```powershell
# Windows
.\env\Scripts\Activate.ps1

# If you get execution policy error:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\env\Scripts\Activate.ps1
```

#### 2. Install Dependencies
```powershell
pip install -r requirements.txt
```

#### 3. Run the Development Server
```powershell
python manage.py runserver
```

#### 4. Visit the Website
Open your browser and go to: `http://127.0.0.1:8000`

### 📦 Project Structure
```
BuildMat/
├── buildmat/
│   ├── templates/
│   │   ├── base.html (Master template)
│   │   └── home.html (Homepage)
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css (Complete styling)
│   │   └── js/
│   │       └── main.js (Interactivity)
│   ├── settings.py
│   ├── urls.py
│   └── views.py
├── blog/ (Django app, future use)
├── manage.py
└── requirements.txt
```

### 📤 Pushing to GitHub
To push this project to GitHub:

1. Make sure your repository is created at: https://github.com/GozieVA/BuildMat
2. Run the push script:
   ```powershell
   .\push-to-github.ps1
   ```
3. Or push manually:
   ```powershell
   git push -u origin main
   # or
   git push -u origin master
   ```

### 🚧 Phase 2 (Future Plans)
- Database integration
- User authentication
- Product search & filtering
- Shopping cart
- Supplier dashboards
- Real product data
- Order management
- Payment integration

---

**© 2026 BuildMat.com. All rights reserved.
