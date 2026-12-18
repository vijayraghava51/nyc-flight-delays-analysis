✈️ NYC Flight Delays Analysis (2013)

An end-to-end data analytics project: I cleaned and analyzed 336,776 flights from New York City airports and built an interactive dashboard to explore what causes delays.

Tools: Python · pandas · matplotlib · Plotly · Streamlit · Jupyter Notebook

🎯 Goal

Find out which airlines, airports, months and times of day have the worst flight delays, so travelers know when and how to fly.

📊 Dataset
	
File		flights.csv
Size		336,776 flights, 21 columns
Period		2013
Airports	EWR (Newark), JFK, LGA (LaGuardia)
Airlines	16

🔧 What I Did
1.Explored the data: shape, data types, missing values, duplicates.
2.Cleaned it: removed 9,430 cancelled or diverted flights (2.8%) from the delay analysis, added weekday and a "late" flag (arrived more than 15 minutes late).
3.Analyzed it with groupby by airline, airport, month, hour and weekday (327,346 completed flights).
4.Visualized the results with charts.
5.Built a dashboard with filters, summary cards and interactive charts.

🔍 Key Findings
Question				Answer
Overall delay			Average departure delay 12.6 min, arrival delay 6.9 min; 23.7% of flights arrive late
Worst airlines			Frontier (21.9 min), AirTran (20.1 min), ExpressJet (15.8 min)
Best large airlines		American (0.4 min), Delta (1.6 min)
Worst airport			Newark: 15.0 min (JFK 12.0, LGA 10.3)
Worst months			July (21.5 min), June (20.7 min), December (16.5 min)
Best month				November (5.4 min)
Time of day				Delays grow from 0.7 min at 5 AM to about 24 min in the evening
Weekday					Thursday worst (16.0 min), Saturday best (7.6 min)

Recommendation: fly in the morning, avoid evenings in summer and December.

📈 Charts

Delay by airline Delay by month Delay by hour

🖥️ Dashboard

An interactive Streamlit dashboard with:

	~Filters for airline, origin airport and months
	~5 summary cards (flights, delays, late %, cancellations)
	~Charts by airline, airport, month, hour and weekday, plus a weekday-by-hour heatmap
	~Top destinations and worst routes
	~Download button for the filtered data

Live demo: add your Streamlit link here after deploying

📁 Project Structure
Flight EDA Project/
├── flights.csv                       # Dataset
├── NYC_Flight_Delays_Analysis.ipynb  # Analysis notebook
├── app.py                            # Streamlit dashboard
├── requirements.txt                  # Libraries needed
├── chart1_airlines.png
├── chart2_months.png
├── chart3_hours.png
├── NYC_Flight_Delays_Report.docx     # Written report
├── .gitignore
└── README.md

▶️ How to Run

1. Install the libraries

	pip install -r requirements.txt

2. Run the dashboard

	streamlit run app.py

It opens in your browser at http://localhost:8501.

3. Or open the notebook

	pip install notebook
	jupyter notebook

Open NYC_Flight_Delays_Analysis.ipynb and click Cell → Run All.

	Keep flights.csv in the same folder as app.py and the notebook.

⚠️ Limitations
	~Only one year of data (2013).
	~Cancelled and diverted flights are excluded from delay averages.
	~No weather data, so the analysis shows when delays happen, not why.
	~Airlines with very few flights (for example Alaska 709, Hawaiian 342) have less reliable averages.

🚀 Future Improvements
	~Add weather data to explain delay causes.
	~Add more years to check if patterns repeat.
	~Predict delays with a machine learning model.

👤 Author

Renangi Vijaya Raghava · https://github.com/vijayraghava51