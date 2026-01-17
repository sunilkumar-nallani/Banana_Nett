# 🍌 Banana Shelf-Life Predictor (AI Against Food Waste)

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://banana-ripeness-app.streamlit.app)
![PyTorch](https://img.shields.io/badge/PyTorch-%23EE4C2C.svg?style=flat&logo=PyTorch&logoColor=white)
![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green)

## 🌍 The Problem: Food Waste
Every year, millions of tons of produce go to waste simply because we misjudge freshness. "Is this banana still good?" is a question that leads to unnecessary throwing away of food.

**This project aims to solve that.** Instead of vaguely guessing, we use Computer Vision to scientifically predict the **exact shelf-life** of a banana.

## 🧠 What This Project Does
This is not a simple "Fresh vs. Rotten" classifier. It is a **Regression Model**.

* **Input:** A photo of a banana from your mobile phone.
* **AI Logic:** A fine-tuned ResNet-18 Neural Network analyzes texture, brown spots, and color gradients.
* **Output:** A precise numerical prediction (e.g., *"You have 3.4 days left"*).

## 🚀 Key Technical Features
* **Regression Architecture:** Modified the final layer of a pre-trained ResNet-18 to output a continuous temporal value instead of classification labels.
* **Small Data Strategy:** Overcame the challenge of a limited dataset (22 images) using **Aggressive Data Augmentation** (Random Rotation, Flips, Lighting Noise) to simulate thousands of variations.
* **Transfer Learning:** Leveraged ImageNet feature extraction to handle real-world lighting and backgrounds effectively.
* **End-to-End Deployment:** Full-stack app built with **Streamlit** for instant, mobile-friendly inference.

## 📊 Model Performance
Despite the small dataset, the model achieves impressive real-world accuracy:
* **Mean Absolute Error (MAE):** ~0.57 Days
* **Interpretation:** On average, the AI's prediction is accurate to within **13 hours** of the actual spoilage date.

## 🛠️ Tech Stack
* **Language:** Python
* **Deep Learning:** PyTorch, Torchvision
* **Model:** ResNet-18 (Pre-trained)
* **Web App:** Streamlit
* **Data Processing:** Pandas, Pillow, NumPy

## 💻 How to Run Locally

1.  **Clone the repo:**
    ```bash
    git clone [https://github.com/your-username/banana-ripeness-app.git](https://github.com/your-username/banana-ripeness-app.git)
    cd banana-ripeness-app
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the app:**
    ```bash
    streamlit run app.py
    ```

## 🔮 Future Improvements
* **Expand Dataset:** Collect data under warm/cool lighting conditions to improve generalization.
* **Multi-Fruit Support:** Extend the regression logic to Avocados,Mangoes and many other fruits.
* **Feedback Loop:** Add a "Correct the AI" button to collect user data for Active Learning.

---
*Built with 🍌 by Sunil Kumar Nallani*
