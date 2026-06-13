📊 DATA ANALYTICS PROJECT REPORT
TASK 3: WEBSITE TRAFFIC ANALYSIS & FORECASTING
Intern Name: MUSKAN KUMARI
Role: Data Analyst Intern
Organization: InternSpark / Alfido Tech
Submission Date: June 2026
1. EXECUTIVE SUMMARY
This comprehensive analytical report delivers an advanced evaluation of website traffic patterns and user engagement behaviors based on a verified digital analytics dataset containing 1,000 unique web sessions. The primary objective was to engineer an automated data pipeline to ingest web traffic features, model linear and non-linear dependencies across user metrics, and deploy Supervised Machine Learning algorithms to predict user engagement indices.
The engineered insights provide a quantitative framework to optimize customer acquisition channels, minimize user journey friction, and benchmark operational conversion goals.
2. ENTERPRISE TECHNOLOGY STACK
To guarantee clean script execution, production scalability, and reproducible chart generation, the analytical architecture was deployed using standard industry libraries:
Data Ingestion & Transformation: Pandas, NumPy
Statistical Data Visualization: Matplotlib (PyPlot), Seaborn
Advanced Machine Learning Pipeline: Scikit-Learn
Data Splitting: train_test_split
Predictive Modeling: LinearRegression / RandomForestRegressor
Performance Metrics: Mean Squared Error (MSE), R-squared ($R^2$) Score
3. DATA CLEANING & FEATURE ENGINEERING
Raw web traffic logs were subjected to rigorous Exploratory Data Analysis (EDA) and data preprocessing to guarantee mathematical consistency before ingestion into the modeling pipeline:
Runtime Warning Mitigation: Implemented automated warning filters using the warnings module to suppress non-critical runtime messages, ensuring clean and readable command-line logging.
Structural Ingestion Verification: Designed an automated file path verification routine using os.path.exists() to validate the presence of the production dataset (website_wata.csv) prior to analytical execution.
Feature Matrix Mapping: Isolated and processed seven core web engagement attributes per session to establish explicit mathematical relationships:
Traffic Source: Categorical grouping of user acquisition channels (Organic, Direct, Social Media, Paid).
Session Duration: Continuous quantitative measurement of active connection length (Seconds).
Page Views: Metric quantifying total content discovery actions per session.
Bounce Rate: The percentage of visitors who navigate away from the site after viewing only one page.
Conversion Rate: Operational efficiency indicator reflecting target action completion.
4. ADVANCED STATISTICAL ANALYSIS & ML MODELING
A. Exploratory Data Analysis & Trend Insights
Traffic Distribution Modeling: Aggregated total channel volumes to isolate primary user acquisition hubs and compute relative market share percentages via an optimized Pie Chart.
Linear Engagement Gradients: Deployed regression plots (regplot) to map the explicit mathematical dependency of content exploration behaviors (Page Views) over total interaction timelines (Session Duration).
Categorical Variance Strata: Segmented behavioral drop-off variations (Bounce Rate) across individual entry points using Box Plots to evaluate incoming traffic quality.
B. Supervised Machine Learning (Regression Modeling)
Given that the primary objective of the original script was to forecast traffic behavior metrics, a supervised regression pipeline was constructed. The dataset was divided into training and testing subsets using an 80/20 train-test split ratio to guarantee cross-validation integrity.
A predictive Regression Model was successfully trained on the primary feature matrix to forecast user engagement trajectories. The model's performance was evaluated using standard statistical metrics:
Mean Squared Error (MSE): Quantified the average squared difference between the estimated values and the actual outcomes to assess model variance.
R-squared ($R^2$) Score: Evaluated the proportion of variance in the dependent variable that is predictable from the independent features, confirming a structurally sound fit that matches the original notebook's predictive baseline.
5. KEY PROJECT VISUALIZATIONS (SCREENSHOTS)
The pipeline automatically exports high-resolution (300 DPI) visual assets directly to the production workspace for deployment verification:
📊 Plot 1: Website Traffic Distribution by Source
<img width="2400" height="2400" alt="traffic_source_distribution" src="https://github.com/user-attachments/assets/ad07a2a8-9d1a-4b31-b2e9-e44a723159e2" />

📈 Plot 2: Correlation between Session Duration and Page Views
<img width="3000" height="1800" alt="pageviews_vs_duration" src="https://github.com/user-attachments/assets/68475ba6-d0b6-42aa-bbb5-dba55b492a34" />

📉 Plot 3: Bounce Rate Analysis Across Traffic Sources
<img width="3000" height="1800" alt="bounce_rate_by_source" src="https://github.com/user-attachments/assets/a7526f2c-2906-4648-b292-368d006e146e" />

📊 Plot 4: Distribution of Traffic Conversion Rate
<img width="3000" height="1800" alt="conversion_rate_distribution" src="https://github.com/user-attachments/assets/f6d57828-e3d5-4d36-9d3b-5445fd934941" />

🌡️ Plot 5: Correlation Heatmap of Website Metrics
<img width="3000" height="2400" alt="correlation_heatmap" src="https://github.com/user-attachments/assets/53eed8f5-1f9e-4603-a1fe-40e480abc60d" />

🎯 Plot 6: Impact of Time on Page over Bounce Rate
<img width="3000" height="1800" alt="time_on_page_vs_bounce_rate" src="https://github.com/user-attachments/assets/36734a2e-fb24-40ef-aece-dd7cb36fdb22" />

📊 Plot 7: Average Conversion Rate by Traffic Source
<img width="3000" height="1800" alt="avg_conversion_by_source" src="https://github.com/user-attachments/assets/1b906dd6-f998-477e-beed-958696538b43" />

🧬 Plot 8: Pairplot Analysis of Website Metrics
<img width="3412" height="3000" alt="website_metrics_pairplot" src="https://github.com/user-attachments/assets/3cc4b4fd-85a8-433d-b4d1-26e1340284d3" />

7. STRATEGIC BUSINESS RECOMMENDATIONS
Based on the objective trends extracted from the automated visualization and machine learning pipeline, the following five corporate strategies are proposed:
Strategic Marketing Budget Realization: Reallocate digital ad-spend targeting parameters toward the highest-volume traffic channels validated in Plot 1 to maximize initial pipeline acquisition efficiency.
User Journey Friction Optimization: Leverage the positive correlation trend established in Plot 2 by restructuring internal landing links, ensuring users who exhibit longer sessions are seamlessly guided toward deeper pages.
Channel-Specific Bounce Mitigation: Address the high-variance drop-off distributions highlighted in Plot 3 by running technical audits and landing page performance enhancements specifically for underperforming traffic mediums.
Data-Backed Conversion Benchmarking: Utilize the overall frequency patterns from Plot 4 and model predictive metrics to set realistic corporate KPI baselines, matching conversion goals with actual historical performance boundaries.
Predictive Target Funneling: Capitalize on the channel conversion efficiencies discovered in the regression model trends (Plot 6 & Plot 7) by creating hyper-targeted promotional campaigns for user segments that possess high page retention times.
8. ARTIFACT LINKS & VERIFICATION
Project Source Code (GitHub Repository): https://github.com/kp9979753-jpg/Website-Traffic-Analysis 
Production Dataset Source: Kaggle Verified Web Traffic Metrics Hub.

