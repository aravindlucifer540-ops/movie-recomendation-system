# Movie Recommendation System

A Streamlit app that recommends movies using TF-IDF similarity.

## Setup

Install the required packages:

```powershell
pip install streamlit pandas scikit-learn
```

Generate the model files from the included movie dataset:

```powershell
python movie.py
```

Start the app:

```powershell
streamlit run app.py
```

`similarity.pkl` is generated locally by `movie.py` and is not included in this repository because it exceeds GitHub's 100 MB file limit.
