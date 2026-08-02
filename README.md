# 📱 Contactless Fingerprint Quality Control System

A Computer Vision-based Fingerprint Image Quality Assessment System developed using **Python**, **OpenCV**, and **Streamlit**.

The system evaluates the quality of a contactless fingerprint image before biometric matching by performing multiple image quality checks and providing a composite quality score with user guidance.

---

# 🚀 Features

✔ Blur Detection

✔ Brightness Assessment

✔ Glare Detection

✔ ROI (Region of Interest) Completeness

✔ Ridge Clarity Estimation

✔ Composite Quality Score

✔ PASS / FAIL Decision

✔ User Guidance

✔ Interactive Streamlit Web Application

✔ Batch Dataset Testing

✔ CSV Report Generation

---

# 🛠 Technologies Used

- Python 3.11
- OpenCV
- NumPy
- Pandas
- Streamlit

---

# 📂 Project Structure

```
contactless-fingerprint-qc/

│── quality_app.py
│── quality_assessment.py
│── test_quality.py
│── requirements.txt
│── README.md
│── report.pdf
│── test_results.csv

└── test_dataset
      ├── blurry
      ├── dark
      ├── glare
      └── good
```

---

# 🔍 Quality Assessment Pipeline

The system performs the following image quality checks:

## 1. Blur Detection

Uses the **Variance of Laplacian** method to estimate image sharpness.

Output:

- Blur Score
- PASS / FAIL

---

## 2. Brightness Detection

Computes the average grayscale intensity.

Checks whether the image is:

- Too Dark
- Too Bright
- Normal

---

## 3. Glare Detection

Detects excessive reflections caused by flash or lighting.

Outputs:

- Glare Ratio
- PASS / FAIL

---

## 4. ROI Completeness

Estimates whether the complete fingerprint is visible inside the image.

Outputs:

- ROI Coverage
- PASS / FAIL

---

## 5. Ridge Clarity

Uses a Gabor Filter to estimate ridge visibility.

Outputs:

- Ridge Score
- PASS / FAIL

---

# 📊 Composite Quality Score

The five quality metrics are normalized and combined into a weighted composite score.

Weights:

- Blur = 25%
- Brightness = 15%
- Glare = 15%
- ROI = 20%
- Ridge = 25%

Final Score:

0 – 100

---

# 💡 Guidance Messages

Depending on the detected issue, the system suggests corrective actions.

Examples:

- Hold your camera steady.
- Move to a brighter area.
- Avoid direct light.
- Move finger closer.
- Clean camera lens.

---

# ▶ Installation

Clone the repository

```
git clone <repository_url>
```

Install dependencies

```
pip install -r requirements.txt
```

---

# ▶ Running the Application

Start the Streamlit application

```
streamlit run quality_app.py
```

The application will open automatically in your browser.

---

# 🧪 Batch Testing

Run

```
python test_quality.py
```

Outputs

- Quality report
- CSV results
- PASS / FAIL summary

---

# 📸 Supported Image Types

- PNG
- JPG
- JPEG

---

# 📈 Sample Output

Overall Quality

```
PASSED
Composite Score: 88.7 / 100
```

Quality Checks

```
Blur            PASS
Brightness      PASS
Glare           PASS
ROI             PASS
Ridge           PASS
```

Guidance

```
Good capture - Ready for processing.
```

---

# 🔮 Future Improvements

- NFIQ 2 Integration
- Deep Learning-based Quality Assessment
- Live Camera Capture
- Automatic Finger Segmentation
- Ridge Orientation Estimation
- Minutiae Quality Assessment
- Mobile Application Support

---

assess link

https://fingerprint-quality-control.streamlit.app/

# 👨‍💻 Author

vamsi Krishna Pagoti

Contactless Fingerprint Quality Control System

Developed using Python, OpenCV, and Streamlit.
