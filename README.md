
# Singapore Flat Price Prediction 🏙️

A machine learning regression project predicting **resale prices of Singapore flats** using public transaction data (1990–present).

---

## 📂 Dataset
- Source: Singapore resale flat transaction records  
- Combined 5 CSV files (1990–present)  
- Target: `resale_price`  
- Key features: `town`, `flat_type`, `storey_range`, `floor_area_sqm`, `flat_model`, `year`

---

## ⚙️ Preprocessing
- Combined multiple CSVs into a single dataset  
- Dropped columns with excessive nulls and unwanted (`remaining_lease` & 'block')  
- Extracted year from month  
- Label for categorical features  
- Train–Test Split (80–20)

---

## 🤖 Models Trained
| Model | R² Score | RMSE |
|-------|-----------|------|
| Linear Regression | 0.768 | 88053.60 |
| Decision Tree | 0.971 | 30968.28 |
| Random Forest | 0.980 | 25676.04 |

**Best Model:** Random Forest Regressor 🌲

---

## 📊 Visualizations  
- Actual vs Predicted Plot  
- Model Comparison Charts (R² & RMSE)

![Prediction Plot](prediction_vs_actual.png)

---

## 🧠 Tech Stack
- Python, Pandas, NumPy  
- Scikit-learn, Matplotlib, Seaborn  
- Jupyter 

---

## 💾 Files
- `rf_model.pkl` → Trained Random Forest model  
- `prediction_vs_actual.png` → Model performance visualization  
- `Singapore_Flat_Price_Prediction.pdf` → Clean project summary  

---

## 🚀 Author
**Lavanya S.** — Data Science Enthusiast | Machine Learning Learner  
