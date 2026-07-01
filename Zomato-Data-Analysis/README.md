# 🍽️ Zomato Restaurant Data Analysis

Exploratory data analysis of 148 restaurant listings from Zomato, exploring ratings, cost, popularity (votes), and service features like online ordering and table booking.

## 📌 Project Overview

This project analyzes a Zomato restaurant dataset to answer questions like:

- How are restaurant ratings distributed?
- Does offering online ordering or table booking correlate with higher ratings?
- Which restaurants are the highest rated and most popular?
- How do cost, votes, and rating relate to one another?

## 📁 Project Structure

```
zomato-data-analysis/
├── data/
│   └── Zomato-data.csv          # Raw dataset
├── images/                      # Exported chart images
├── notebooks/
│   └── zomato_analysis.ipynb    # Main analysis notebook
├── app.py                       # Streamlit interactive dashboard
├── requirements.txt
├── LICENSE
└── README.md
```

## 📊 Dataset

The dataset contains 148 restaurant records with the following columns:

| Column | Description |
|---|---|
| `name` | Restaurant name |
| `online_order` | Whether online ordering is available (Yes/No) |
| `book_table` | Whether table booking is available (Yes/No) |
| `rate` | Rating out of 5 (e.g. `4.1/5`) |
| `votes` | Number of user votes/reviews |
| `approx_cost(for two people)` | Approximate cost for two people |
| `listed_in(type)` | Restaurant category (Dining, Cafes, Buffet, Other) |

## 🔍 Key Findings

- **Ratings skew positive.** The average rating is **3.63** (median **3.7**), with most restaurants clustered between 3.5 and 4.3 — very few fall below 3.0.
- **Dining dominates the dataset**: 110 of 148 restaurants (74%) are listed as *Dining*, followed by *Cafes* (23), *Other* (8), and *Buffet* (7).

  ![Restaurant type breakdown](images/restaurant_type_counts.png)

- **Online ordering is associated with higher ratings.** Restaurants offering online orders average a **3.86** rating vs **3.49** for those that don't.

  ![Online order vs rating](images/online_order_vs_rating.png)

- **Table booking shows an even bigger gap.** Restaurants that support table booking average **4.19**, compared to **3.60** for those that don't — though only 8 of 148 restaurants offer this feature, so the sample is small.

  ![Book table vs rating](images/book_table_vs_rating.png)

- **Votes correlate positively with rating (r ≈ 0.49).** More popular, heavily-reviewed restaurants tend to be rated higher, not lower.

  ![Votes vs rating](images/votes_vs_rating.png)

- **Cost has only a weak relationship with rating (r ≈ 0.28)** — price alone isn't a strong signal of restaurant quality in this sample.

  ![Correlation heatmap](images/correlation_heatmap.png)

- **Top rated restaurants** include Onesta (4.6★, 2,556 votes), Empire Restaurant (4.4★, 4,884 votes), and Meghana Foods (4.4★, 4,401 votes).

  ![Top 10 restaurants](images/top_10_restaurants.png)

## 🛠️ Tech Stack

- Python 3.10
- pandas, numpy — data manipulation
- matplotlib, seaborn — visualization
- Jupyter Notebook

## 🚀 Getting Started

Clone the repo and set up a virtual environment:

```bash
git clone https://github.com/<your-username>/zomato-data-analysis.git
cd zomato-data-analysis
python -m venv .venv
source .venv/bin/activate   # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

For notebook work (matplotlib, seaborn, Jupyter), install the extra dev dependencies:

```bash
pip install -r requirements-dev.txt
```

Then launch the notebook:

```bash
jupyter notebook notebooks/zomato_analysis.ipynb
```

## 📊 Interactive Dashboard (Streamlit)

Beyond the notebook, this project includes a live interactive dashboard (`app.py`) with filters for restaurant type, online ordering, table booking, cost, and rating.

**Run it locally:**

```bash
streamlit run app.py
```

This opens the dashboard in your browser at `http://localhost:8501`.

**Deploy it for free (public link):**

1. Push this repo to GitHub (see below)
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub
3. Click **"New app"**, select this repository, branch `main`, and set the main file path to `app.py`
4. Click **Deploy** — you'll get a public URL like `https://your-app-name.streamlit.app`

## 📈 Next Steps

- Bring in locality/geographic data to analyze rating patterns by area
- Add cuisine-level analysis if cuisine data becomes available
- Build a simple model to predict rating from cost, votes, and category

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.
