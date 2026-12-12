\# CreatorIQ – Creator Economy Analytics \& Revenue Intelligence



CreatorIQ is a Python-based analytics platform designed to analyze creator performance, understand revenue trends, forecast future creator income, evaluate brand deal fairness, and measure influencer marketing campaign ROI.



The project demonstrates how data analytics can support better decision-making in the creator economy.



\## Key Features



\### 1. Creator Performance Analytics

\- Analyze 500 synthetic creator profiles.

\- Evaluate followers, views, likes, comments, and engagement rates.

\- Compare creator performance across platforms and categories.

\- Identify top-performing creators.



\### 2. Campaign Analytics

\- Analyze 1,000 synthetic marketing campaigns.

\- Calculate campaign ROI and revenue-to-spend ratio.

\- Compare campaign profitability by category.

\- Identify profitable and loss-making campaigns.



\### 3. Revenue Forecasting

\- Analyze historical creator revenue.

\- Generate illustrative three-month revenue forecasts.

\- Compare forecasted revenue across creators.

\- Visualize monthly revenue trends.



\### 4. Brand Deal Fairness Scoring

\- Estimate a fair brand deal price using creator metrics.

\- Consider followers, average views, engagement, and category.

\- Compare offered prices with estimated prices.

\- Classify offers relative to the model's market estimate.



\## Technology Stack



\- Python

\- Pandas

\- NumPy

\- Matplotlib

\- Seaborn

\- Plotly

\- Streamlit

\- Scikit-learn

\- Pytest



\## Project Structure



```text

CreatorIQ/

│

├── app/

│   ├── Home.py

│   └── pages/

│

├── data/

│   ├── raw/

│   └── processed/

│

├── src/

│   ├── config.py

│   ├── data\_generator.py

│   ├── data\_cleaning.py

│   ├── data\_loader.py

│   ├── data\_analysis.py

│   ├── revenue\_analysis.py

│   ├── revenue\_forecast.py

│   ├── deal\_fairness.py

│   └── campaign\_analysis.py

│

├── tests/

│   └── test\_revenue\_forecast.py

│

├── models/

├── reports/

├── requirements.txt

└── README.md

```



\## Installation and Setup



\### 1. Clone the repository



```bash

git clone https://github.com/Salonikhivansara/CreatorIQ.git

cd CreatorIQ

```



\### 2. Create a virtual environment



```bash

python -m venv .venv

```



\### 3. Activate the environment



Windows:



```bash

.venv\\Scripts\\activate

```



\### 4. Install dependencies



```bash

pip install -r requirements.txt

```



\### 5. Generate sample datasets



```bash

python -m src.data\_generator

```



\### 6. Run the data pipeline



Run the project's data cleaning and analytics modules to generate the processed datasets required by the dashboard.



\### 7. Launch the dashboard



```bash

streamlit run app/Home.py

```



\## Testing



Run automated tests:



```bash

python -m pytest -v

```



Current test status: \*\*7 tests passed.\*\*



\## Sample Project Results



| Metric | Result |

|---|---:|

| Synthetic creators | 500 |

| Creator analytics records | 6,000 |

| Synthetic campaigns | 1,000 |

| Forecast records | 1,500 |

| Average campaign ROI | -30.80% |

| Profitable campaigns | 210 |

| Loss-making campaigns | 790 |



\## Important Notes and Limitations



\- The project currently uses synthetic demonstration data.

\- Revenue forecasts are illustrative baseline estimates, not guaranteed earnings.

\- Brand deal fairness scores are prototype estimates and are not validated market prices.

\- Campaign ROI is calculated using attributed revenue and campaign budget. It does not include all operating costs, fees, or product costs.

\- Results should not be interpreted as actual market benchmarks.



\## Future Improvements



\- Integrate authorized social media platform APIs.

\- Add creator CSV uploads.

\- Develop machine learning-based revenue forecasting.

\- Improve brand deal pricing with real market data.

\- Add campaign performance prediction.

\- Deploy the dashboard online.



\## Author



\*\*Saloni Khivansara\*\*



GitHub: https://github.com/Salonikhivansara



\---



\*CreatorIQ – Turning creator economy data into actionable insights.\*

