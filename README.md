# LeadCRM (Lead Management System)

A sleek, professional Django-based application for managing sales leads, featuring a modern dashboard with real-time pipeline metrics and a highly polished "Dark SaaS" aesthetic.

## 🌟 Features

* **Modern Dashboard:** Visual statistics and conversion tracking using beautifully styled progress bars and circular charts.
* **Lead Tracking:** Add, view, and update client information, including their company, source of contact, and current pipeline status.
* **Professional UI:** A highly refined dark-mode interface built with TailwindCSS, featuring a floating navigation sidebar and glass-panel effects.
* **Responsive Design:** Ensures a clean and readable interface on any screen size.

## 🛠 Tech Stack

* **Backend:** Python & Django
* **Database:** SQLite (default)
* **Frontend:** HTML5, CSS3, TailwindCSS (via CDN), Inter & JetBrains Mono Fonts

## 🚀 Getting Started

Follow these steps to set up the project locally on your machine.

### Prerequisites
* Python 3.8+ installed
* (Optional but recommended) A virtual environment

### Installation

1. **Clone the repository** (if applicable):
   ```bash
   git clone <your-repository-url>
   cd leadmangement_system/lead_managemnt
   ```

2. **Create and activate a virtual environment:**
   ```bash
   # On macOS and Linux:
   python3 -m venv venv
   source venv/bin/activate
   
   # On Windows:
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install Django:**
   ```bash
   pip install django
   ```

4. **Run Database Migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Create a Superuser (Optional - for Admin Access):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Start the Development Server:**
   ```bash
   python manage.py runserver
   ```

7. **Access the App:**
   Open your web browser and navigate to `http://127.0.0.1:8000/`.

## 📂 Project Structure

* `manage.py`: The main Django entry point for running server commands.
* `lead_managemnt/`: The core project configuration folder (settings, urls).
* `leads/`: The primary application directory containing views, models, forms, and the redesigned templates.
  * `templates/leads/base.html`: The core layout and sidebar navigation.
  * `templates/leads/dashboard.html`: The analytics and metrics view.
  * `templates/leads/lead_list.html`: The main table view for all leads.
  * `templates/leads/lead_form.html`: The form view for adding and updating leads.

## 🎨 Design System

The application utilizes a custom TailwindCSS configuration embedded directly in the `base.html` file, relying heavily on professional slate and indigo palettes to mimic high-end corporate software. Icons are minimalist stroke-based SVGs designed for maximum readability.
