# CreatorIQ - Creator Economy Analytics & Revenue Intelligence



CreatorIQ is a Python and Streamlit-based portfolio project for exploring creator performance, revenue trends, influencer marketing campaigns, brand deal pricing, and revenue forecasting.



The project currently uses synthetic demonstration data. Its outputs are intended to demonstrate analytical workflows and should not be interpreted as validated industry benchmarks.



## Key Features



### 1. Creator Performance Analytics

- Analyze 500 synthetic creator profiles.

- Explore followers, views, likes, comments, and engagement.

- Compare creators across platforms and categories.

- Identify top-performing creators using available metrics.



### 2. Campaign Analytics

- Analyze 1,000 synthetic marketing campaigns.

- Calculate attributed revenue-to-budget ratios and ROI.

- Compare campaign results by category.

- Summarize profitable and loss-making simulated campaigns.



**Important:** The current campaign ROI results are driven by synthetic data-generation assumptions, including randomly generated CTR, conversion rates, and average order values. The reported average ROI of -30.80% is a simulation output, not evidence of actual campaign performance or a real-world marketing insight.



### 3. Revenue Forecasting

- Analyze historical synthetic creator revenue.

- Generate illustrative three-month creator revenue forecasts.

- Compare forecasts across creators.

- Visualize forecasted monthly revenue trends.



The current forecasting approach uses recent revenue averages and a simple trend adjustment. It has not yet been validated against real creator earnings.



### 4. Brand Deal Fairness Prototype

- Estimate an indicative deal price using creator metrics.

- Compare an offered price with the prototype estimate.

- Display an indicative pricing classification.



The current pricing logic is experimental. Its synthetic deal-price inputs are not validated market data, so estimates must not be treated as reliable market rates.



## Technology Stack



- Python

- Pandas

- NumPy

- Matplotlib

- Seaborn

- Plotly

- Streamlit

- Scikit-learn

- Pytest

- SQLite / SQLAlchemy



## Project Structure



```text

CreatorIQ/

├── app/

│   ├── Home.py

│   └── pages/

├── data/

│   ├── raw/

│   ├── processed/

│   └── external/

├── notebooks/

├── sql/

├── src/

├── tests/

├── models/

├── reports/

│   └── screenshots/

├── docs/

├── requirements.txt

└── README.md

```



## Installation



### 1. Clone the repository



```bash

git clone https://github.com/Salonikhivansara/CreatorIQ.git

cd CreatorIQ

```



### 2. Create and activate a virtual environment



Windows:



```bash

python -m venv .venv

.venv\Scripts\activate

```



### 3. Install dependencies



```bash

pip install -r requirements.txt

```



## Run the Project



### Generate synthetic datasets



```bash

python -m src.data_generator

```



### Launch the Streamlit dashboard



```bash

streamlit run app/Home.py

```



The dashboard expects the required processed datasets to have been generated. Run the relevant data-cleaning and analytics modules before launching it if those files are missing.



## Run Automated Tests



```bash

python -m pytest -v

```



At the current development checkpoint, all 7 automated tests pass:

- 3 data-cleaning tests

- 4 revenue-forecasting tests



## Current Synthetic Demonstration Dataset



| Dataset | Records |

|---|---:|

| Creator profiles | 500 |

| Creator analytics | 6,000 |

| Campaigns | 1,000 |

| Revenue forecast records | 1,500 |



### Example simulation outputs



| Metric | Result |

|---|---:|

| Average simulated campaign ROI | -30.80% |

| Simulated profitable campaigns | 210 |

| Simulated loss-making campaigns | 790 |



These figures describe the current generated dataset and its assumptions. They are not real-world campaign benchmarks.



## Limitations



- Current datasets are synthetic, not connected to real social media accounts.

- Forecasts are baseline estimates, not validated predictions or guaranteed earnings.

- Brand deal pricing is an experimental prototype, not a verified market valuation.

- Campaign ROI uses attributed revenue and campaign budget; it excludes additional costs such as product costs, agency fees, and other operating expenses.

- Synthetic data patterns may not represent real creator or campaign behaviour.



## Planned Improvements



1\. Develop an interactive brand deal pricing calculator.

2\. Improve pricing estimates using views, niche CPM, deliverable type, and price ranges.

3\. Add forecast uncertainty ranges and historical backtesting.

4\. Analyze authorized real creator-channel CSV data.

5\. Develop a Total Audience Value (TAV) analysis notebook.

6\. Add SQL-based analytical reports.

7\. Explore sentiment and audience-retention analysis.

8\. Deploy the dashboard online.



## Author



**Saloni Khivansara**



GitHub: https://github.com/Salonikhivansara



---



CreatorIQ - Turning creator economy data into actionable insights.

