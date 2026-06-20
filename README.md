echo "# network-security-mlops" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/DeepakYadav9892/network-security-mlops.git
git push -u origin main



git remote add origin https://github.com/DeepakYadav9892/network-security-mlops.git
git branch -M main
git push -u origin main




# Network Security System with MLOps Pipeline

An end-to-end MLOps project that automates the ingestion of network traffic data, performs validation and ETL transformations, trains robust machine learning models to detect anomalies/phishing attempts, and deploys the system seamlessly via a CI/CD pipeline.

---

## 🚀 Key Features

* **Automated Data Ingestion:** Integrated with **MongoDB Atlas** for secure, scalable cloud data retrieval.
* **Rigorous Data Validation:** Validates data schemas automatically before processing to ensure zero downstream data type errors.
* **Modular ETL Transformation:** Handles missing values, scaling, and feature engineering cleanly using a robust data transformation pipeline.
* **Advanced Model Tracking:** Leverages **MLflow** for robust experiment tracking, metrics logging, and model versioning.
* **Production-Ready Deployment:** Containerized using **Docker** and deployed directly to **AWS EC2** using continuous deployment (**GitHub Actions**).

---

## 📁 Project Structure

```text
├── .github/workflows/   # CI/CD GitHub Actions workflow files
├── networksecurity/     # Main source code directory
│   ├── components/      # Data Ingestion, Validation, Transformation, Model Trainer
│   ├── entity/          # Schema definition and configuration entities
│   ├── pipeline/        # Complete Training & Batch Prediction pipelines
│   └── utils/           # Helper functions & database drivers
├── templates/           # Web app user interface components
├── app.py               # Main application entry point
├── Dockerfile           # Docker container configurations
├── requirements.txt     # Project dependencies
└── setup.py             # Packaging script
```



## Technology Stack

* **Language:** Python
* **Database:** MongoDB Atlas
* **ML Library:** Scikit-Learn
* **Experiment Tracking:** MLflow / Dagshub
* **Containerization:** Docker
* **Cloud Infrastructure:** AWS (ECR, S3, EC2)
* **CI/CD:** GitHub Action


## ⚙️ Getting Started

### 1. Clone the Repository

git clone [https://github.com/YOUR_USERNAME/network-security-mlops.git](https://github.com/YOUR_USERNAME/network-security-mlops.git)
cd network-security-mlops


### 2. Set Up Environment Variables

Create a `.env` file in the root directory and add your connection string:

MONGO_DB_URL="mongodb+srv://`<username>`:`<password>`@cluster0.mongodb.net/?retryWrites=true&w=majority"


3. ### Install Dependencies

   pip install -r requirements.txt
4. ### Run the Training Pipeline

   python main.py
5. ### Run the Application
6. python app.py
