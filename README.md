IPL LIVE MATCH PREDICTION DASHBOARD

OVERVIEW

The IPL Live Match Prediction Dashboard is a web-based application developed using Python and Streamlit. The system predicts the winning probability of a cricket team based on live match conditions such as target score, current score, wickets lost, and overs remaining.

The application provides real-time match analysis, calculates important cricket metrics, and displays the results through an interactive dashboard and graphical visualizations.

FEATURES

• Win Probability Prediction
• Current Run Rate (CRR) Calculation
• Required Run Rate (RRR) Calculation
• Predicted Final Score
• Live Match Scorecard
• Winning Probability Graph
• IPL-Themed User Interface
• Real-Time Match Analysis

TECHNOLOGIES USED

• Python
• Streamlit
• Matplotlib
• Random Module

PROJECT STRUCTURE

IPL-Live-Match-Prediction

├── app.py
├── requirements.txt
├── README.txt
└── assets/

INSTALLATION

Step 1: Clone the Repository

git clone https://github.com/yourusername/ipl-live-match-prediction.git

Step 2: Navigate to the Project Directory

cd ipl-live-match-prediction

Step 3: Install Dependencies

pip install -r requirements.txt

Step 4: Run the Application

streamlit run app.py

HOW IT WORKS

1. Enter the batting team name.
2. Enter the target score.
3. Enter the current score.
4. Enter wickets lost.
5. Enter overs left.
6. Click the "Predict Match Outcome" button.
7. View the match analysis and prediction results.

CALCULATIONS

Current Run Rate (CRR)

CRR = Current Score / Overs Completed

Required Run Rate (RRR)

RRR = Runs Needed / Overs Left

Predicted Score

Predicted Score = Current Score + (Current Run Rate × Overs Left)

OUTPUTS

The dashboard displays:

• Team Scorecard
• Current Run Rate
• Required Run Rate
• Predicted Score
• Winning Probability
• Match Outcome Prediction
• Probability Progression Graph

FUTURE ENHANCEMENTS

• Machine Learning-Based Prediction Model
• Historical IPL Data Integration
• Live Match API Integration
• Team Performance Analysis
• Powerplay Analysis
• Death Overs Analysis
• Interactive Plotly Visualizations
• Match Simulation Engine

APPLICATIONS

• Cricket Analytics
• Sports Forecasting
• Data Science Projects
• Educational Demonstrations
• Real-Time Sports Dashboards

CONCLUSION

The IPL Live Match Prediction Dashboard demonstrates how cricket match statistics can be analyzed to estimate match outcomes. The application combines probability calculations, visualization, and interactive user interfaces to provide meaningful insights into live cricket matches.

AUTHOR

Adhiban Chakkaravarthy
B.Tech Artificial Intelligence and Data Science
Peri Institute of Technology
