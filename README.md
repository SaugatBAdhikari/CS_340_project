# Grazioso Salvare Rescue Animal Dashboard

## Project Rationale and Methodology

### 1. Functional Overview
The goal of this project was to develop an interactive dashboard for Grazioso Salvare to identify and categorize dogs for search-and-rescue training. The application allows users to filter the Austin Animal Center dataset based on specific rescue profiles:

* **Water Rescue:** Specific retriever breeds, intact females, aged 26–156 weeks.
* **Mountain/Wilderness Rescue:** High-stamina breeds (GSD, Husky, etc.), intact males, aged 26–156 weeks.
* **Disaster/Individual Tracking:** Scent-driven and protection breeds, intact males, aged 20–300 weeks.

The dashboard dynamically updates a Data Table, a Breed Distribution Pie Chart, and a Geolocation Map based on these filters.

### 2. Tools and Rationale
The project follows the Model-View-Controller (MVC) design pattern to ensure a clean separation of concerns:

#### Model: MongoDB
* **Why MongoDB?** MongoDB was chosen as the database because of its document-oriented structure. Animal shelter data is often semi-structured; MongoDB's use of BSON (binary JSON) allows for flexible schemas that map naturally to Python dictionaries.
* **Python Integration:** Using the `pymongo` library, we created a custom CRUD module (`animal_shelter.py`). This allows the application to perform high-speed queries, such as the `$in` and range-based filters (`$gte`, `$lte`) required for the rescue profiles.

#### View & Controller: Dash Framework (by Plotly)
* **The View:** Dash provides the "View" through high-level Python components (`dash_table`, `dcc.Graph`). This allowed for the creation of a professional web interface (including the Grazioso Salvare logo and unique identifier) without needing extensive HTML/CSS/JavaScript knowledge.
* **The Controller:** Dash handles the "Controller" logic via Python Callbacks (`@app.callback`). These functions listen for user input (like selecting a radio button) and automatically trigger the CRUD module to fetch new data from MongoDB, which then updates the charts and tables instantaneously.

### 3. Resources Used
* **Dash Documentation:** Used for layout design and callback implementation.
* **Plotly Express:** Used to generate the Breed Distribution Pie Chart.
* **Dash Leaflet:** Utilized for the geolocation map tracking animal positions.
* **PyMongo Documentation:** Used to refine the CRUD operations within the Python module.

---

## Getting Started

*(Note: Add your setup instructions here so others can run your project!)*

### Prerequisites
* Python 3.x
* MongoDB
* Required Python packages (e.g., `dash`, `pandas`, `pymongo`)

### Installation & Usage
1. Clone the repository.
2. Ensure your MongoDB service is running and the Austin Animal Center dataset is imported.
3. Run the dashboard application:
   ```bash
   python ProjectTwoDashboard.ipynb # Or the appropriate command for your setup
