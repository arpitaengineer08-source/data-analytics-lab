# Global Development & Digital Economy Analytics

**Real-world public data · Python · Pandas · DuckDB · SQL · Streamlit**

Explore how economic scale, internet adoption and labour-market indicators change across selected countries. The project retrieves observations directly from the World Bank public Indicators API; it does not fabricate country observations.

## Questions
- How have GDP per capita and internet usage changed over time?
- Which selected countries have the highest internet adoption?
- How do population and GDP per capita compare?
- Are internet adoption and GDP per capita associated in the selected observations?
- Where are there missing years or incomplete indicator coverage?

## Data source and reproducibility
Source: https://api.worldbank.org/. Country-level annual indicators:
- GDP per capita (current US$): NY.GDP.PCAP.CD
- Population, total: SP.POP.TOTL
- Individuals using the Internet (%): IT.NET.USER.ZS
- Unemployment, total (% of labour force, ILO modelled estimate): SL.UEM.TOTL.ZS

Countries: India, United States, China, Germany and Brazil. Years: 2010–2023. API values may be revised by the World Bank; rerunning later can produce updated observations.

## Run
~~~bash
pip install -r requirements.txt
python src/fetch_data.py
python src/analyze.py
python -m unittest discover -s tests -v
streamlit run app.py
~~~

The fetch step saves raw observations to data/world_bank_indicators.csv; analysis writes summaries to outputs/. Keep the retrieval date with any published snapshot.

## Analytical notes
- GDP per capita is in current US dollars and is not adjusted for inflation or purchasing-power differences.
- Internet-use percentage is a World Bank-reported estimate; missing values are not zero.
- Correlation is descriptive and does not imply that internet access causes higher income.
- Compare countries carefully: indicator methodology, reporting lags and data completeness can differ.

## Structure
- src/fetch_data.py — retrieve public observations from World Bank API
- src/analyze.py — quality checks, latest-year summary and correlation
- sql/indicators_analysis.sql — DuckDB queries
- tests/ — offline unit tests for transformations
- app.py — interactive Streamlit explorer
