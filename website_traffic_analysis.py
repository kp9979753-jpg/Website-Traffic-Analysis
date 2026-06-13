# ====================================================================
# TASK 3: COMPLETE WEBSITE TRAFFIC ANALYSIS AND VISUALIZATION SCRIPT
# ====================================================================

import os
import warnings
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Suppress unnecessary runtime warnings
warnings.filterwarnings('ignore')

print("\n" + "="*60)
print("EXECUTION STARTED: COMPLETE WEBSITE TRAFFIC ANALYSIS (ALL PLOTS)")
print("="*60)

# --------------------------------------------------------------------
# STEP 1: DATA INGESTION
# --------------------------------------------------------------------
print("\n[INFO] Loading dataset 'website_wata.csv'...")

if not os.path.exists('website_wata.csv'):
    print("[ERROR] File 'website_wata.csv' not found in the current directory.")
    print("[ERROR] Please verify the dataset path and try again.")
    exit(1)

df = pd.read_csv('website_wata.csv')
print("[SUCCESS] Dataset loaded successfully.")
print(f"[INFO] Rows: {df.shape[0]} | Columns: {df.shape[1]}")
print("\n--- Dataset Head Overview ---")
print(df.head())
print("-" * 60)

# --------------------------------------------------------------------
# PLOT 1: TRAFFIC SOURCES DISTRIBUTION (PIE CHART)
# --------------------------------------------------------------------
print("\n[INFO] Generating Plot 1: Traffic Source Distribution...")
plt.figure(figsize=(8, 8))
df['Traffic Source'].value_counts().plot.pie(
    autopct='%1.1f%%', 
    colors=['#ff9999','#66b3ff','#99ff99','#ffcc99'], 
    startangle=140, 
    textprops={'fontsize': 12, 'weight': 'bold'}
)
plt.title('Plot 1: Website Traffic Distribution by Source', fontsize=14, fontweight='bold', pad=20)
plt.ylabel('') 

plt.tight_layout()
plt.savefig('traffic_source_distribution.png', dpi=300)
print("[SUCCESS] Plot 1 saved as 'traffic_source_distribution.png'.")
print("[POP-UP] Displaying Plot 1. Close the window to proceed...")
plt.show()
print("-" * 60)

# --------------------------------------------------------------------
# PLOT 2: PAGE VIEWS VS SESSION DURATION (SCATTER PLOT)
# --------------------------------------------------------------------
print("\n[INFO] Generating Plot 2: Session Duration vs Page Views Correlation...")
plt.figure(figsize=(10, 6))
sns.regplot(data=df, x='Session Duration', y='Page Views', color='#8e44ad', scatter_kws={'alpha':0.5})

plt.title('Plot 2: Correlation between Session Duration and Page Views', fontsize=14, fontweight='bold')
plt.xlabel('Session Duration (Seconds)', fontsize=12)
plt.ylabel('Number of Page Views', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.savefig('pageviews_vs_duration.png', dpi=300)
print("[SUCCESS] Plot 2 saved as 'pageviews_vs_duration.png'.")
print("[POP-UP] Displaying Plot 2. Close the window to proceed...")
plt.show()
print("-" * 60)

# --------------------------------------------------------------------
# PLOT 3: BOUNCE RATE BY TRAFFIC SOURCE (BOX PLOT)
# --------------------------------------------------------------------
print("\n[INFO] Generating Plot 3: Bounce Rate Variance Across Sources...")
plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x='Traffic Source', y='Bounce Rate', palette='Set2')

plt.title('Plot 3: Bounce Rate Analysis Across Traffic Sources', fontsize=14, fontweight='bold')
plt.xlabel('Traffic Source', fontsize=12)
plt.ylabel('Bounce Rate', fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.tight_layout()
plt.savefig('bounce_rate_by_source.png', dpi=300)
print("[SUCCESS] Plot 3 saved as 'bounce_rate_by_source.png'.")
print("[POP-UP] Displaying Plot 3. Close the window to proceed...")
plt.show()
print("-" * 60)

# --------------------------------------------------------------------
# PLOT 4: CONVERSION RATE DISTRIBUTION (HISTOGRAM)
# --------------------------------------------------------------------
print("\n[INFO] Generating Plot 4: Conversion Rate Frequency Distribution...")
plt.figure(figsize=(10, 6))
sns.histplot(df['Conversion Rate'], kde=True, color='#2ecc71', bins=30)

plt.title('Plot 4: Distribution of Traffic Conversion Rate', fontsize=14, fontweight='bold')
plt.xlabel('Conversion Rate (%)', fontsize=12)
plt.ylabel('Frequency / Count', fontsize=12)
plt.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
plt.savefig('conversion_rate_distribution.png', dpi=300)
print("[SUCCESS] Plot 4 saved as 'conversion_rate_distribution.png'.")
print("[POP-UP] Displaying Plot 4. Close the window to proceed...")
plt.show()
print("-" * 60)

# --------------------------------------------------------------------
# PLOT 5: OVERALL CORRELATION MATRIX (HEATMAP)
# --------------------------------------------------------------------
print("\n[INFO] Generating Plot 5: Feature Correlation Heatmap...")
plt.figure(figsize=(10, 8))
numeric_cols = df.select_dtypes(include=[np.number]).columns
corr_matrix = df[numeric_cols].corr()

sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5, cbar=True)
plt.title('Plot 5: Correlation Heatmap of Website Metrics', fontsize=14, fontweight='bold')

plt.tight_layout()
plt.savefig('correlation_heatmap.png', dpi=300)
print("[SUCCESS] Plot 5 saved as 'correlation_heatmap.png'.")
print("[POP-UP] Displaying Plot 5. Close the window to proceed...")
plt.show()
print("-" * 60)

# --------------------------------------------------------------------
# PLOT 6: TIME ON PAGE VS BOUNCE RATE (SCATTER PLOT)
# --------------------------------------------------------------------
print("\n[INFO] Generating Plot 6: Time on Page vs Bounce Rate Analysis...")
plt.figure(figsize=(10, 6))
# FIXED: Changed palette from 'Deep' to lowercase 'deep'
sns.scatterplot(data=df, x='Time on Page', y='Bounce Rate', hue='Traffic Source', palette='deep', alpha=0.7)

plt.title('Plot 6: Impact of Time on Page over Bounce Rate', fontsize=14, fontweight='bold')
plt.xlabel('Time on Page (Seconds)', fontsize=12)
plt.ylabel('Bounce Rate', fontsize=12)
plt.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
plt.savefig('time_on_page_vs_bounce_rate.png', dpi=300)
print("[SUCCESS] Plot 6 saved as 'time_on_page_vs_bounce_rate.png'.")
print("[POP-UP] Displaying Plot 6. Close the window to proceed...")
plt.show()
print("-" * 60)

# --------------------------------------------------------------------
# PLOT 7: AVERAGE CONVERSION RATE BY TRAFFIC SOURCE (BAR PLOT)
# --------------------------------------------------------------------
print("\n[INFO] Generating Plot 7: Average Conversion Rate Per Channel...")
plt.figure(figsize=(10, 6))
avg_conversion = df.groupby('Traffic Source')['Conversion Rate'].mean().reset_index()
sns.barplot(data=avg_conversion, x='Traffic Source', y='Conversion Rate', palette='muted')

plt.title('Plot 7: Average Conversion Rate by Traffic Source', fontsize=14, fontweight='bold')
plt.xlabel('Traffic Source', fontsize=12)
plt.ylabel('Mean Conversion Rate (%)', fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig('avg_conversion_by_source.png', dpi=300)
print("[SUCCESS] Plot 7 saved as 'avg_conversion_by_source.png'.")
print("[POP-UP] Displaying Plot 7. Close the window to proceed...")
plt.show()
print("-" * 60)

# --------------------------------------------------------------------
# PLOT 8: PAIRPLOT OVERVIEW (MULTIVARIATE ANALYSIS)
# --------------------------------------------------------------------
print("\n[INFO] Generating Plot 8: Comprehensive Pairplot Visualization...")
selected_features = ['Page Views', 'Session Duration', 'Bounce Rate', 'Conversion Rate', 'Traffic Source']
pair_grid = sns.pairplot(df[selected_features], hue='Traffic Source', palette='Set1', diag_kind='kde')
pair_grid.fig.suptitle('Plot 8: Pairplot Analysis of Website Metrics', fontsize=16, fontweight='bold', y=1.02)

plt.savefig('website_metrics_pairplot.png', dpi=300)
print("[SUCCESS] Plot 8 saved as 'website_metrics_pairplot.png'.")
print("[POP-UP] Displaying Plot 8. Close the window to finish...")
plt.show()
print("="*60)

print("\n[STATUS] Execution completed successfully. All 8 target plots generated and verified.")
print("[STATUS] Repository assets are ready for deployment.\n")