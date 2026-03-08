# ✦ Grand Azure Hotel: Premium Django Hospitality Platform

**Grand Azure Hotel** is a state-of-the-art, full-stack web application designed to deliver an elite digital experience for luxury hospitality. Developed using **Python & Django**, this project combines a high-performance booking engine with a stunning "Glassmorphism" UI and a robust administrative management system.

---

### 🚀 Key Features

*   **🏆 Premium User Experience**: Modern, dark-themed UI featuring Google Fonts (Playfair Display & Outfit), smooth scroll-triggered animations (Intersection Observer API), and a sleek "Glassmorphism" aesthetic.
*   **🏨 Dynamic Booking Engine**: Real-time room reservation system with automated pricing logic and stay-validation.
*   **👤 Member Ecosystem**: Secure User Authentication (Sign up/Login) with personalized features, including:
    *   **Initial-Avatar Logic**: Dynamic navbar that displays the user's name initial in a styled golden circle.
    *   **Personal Profile**: A dedicated member portal to view booking history and reservation statuses.
*   **📊 Integrated Admin BI Dashboard**: A staff-only management layer embedded directly on the homepage, providing live statistics on:
    *   Total Revenue tracking.
    *   Pending booking counts & Arrival schedules.
    *   One-click status updates (Confirm/Cancel) and Inquiry management.
*   **📱 Mobile-First Design**: Fully responsive layout optimized for everything from 4K monitors to smartphones, featuring a sticky blur-effect navigation header.

---

### 🛠️ Tech Stack

*   **Backend**: Python 3.13, Django 6.x
*   **Frontend**: HTML5 (Semantic), CSS3 (Custom Variables/Grid/Flexbox), JavaScript (ES6+)
*   **Database**: SQLite (Development) / PostgreSQL (Production ready)
*   **Environment**: Developed and Hosted via **Google Colab** with Ngrok tunneling.
*   **Assets**: Image processing with Pillow; Icons using UTF-8 symbols for high performance.

---

### 📂 Project Structure

```text
├── hotel/                      # Main App (Backend MVT)
│   ├── static/hotel/           # Stylesheets, JS components, Images
│   ├── templates/hotel/        # Premium UI Templates (Base, Profile, Dashboard)
│   ├── forms.py                # Django Styled Forms (Auth/Inquiry)
│   ├── models.py               # Optimized DB Schema
│   └── views.py                # Business Logic & BI Aggregation
├── media/                      # High-Res Room Assets
└── manage.py                   # Management Engine
```

---

### ⚙️ Installation & Setup

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/your-username/grand-azure-hotel.git
    ```
2.  **Install Dependencies**:
    ```bash
    pip install django pillow
    ```
3.  **Run Migrations**:
    ```bash
    python manage.py migrate
    ```
4.  **Start the Server**:
    ```bash
    python manage.py runserver
    ```

---

### 💡 Project Vision
Grand Azure Hotel was built to prove that luxury hospitality and complex technical efficiency can coexist. By utilizing modern Django features and personalized user journeys, this platform provides a real-world solution for boutique hotels looking to digitize their guest interactions and administrative workflows.
