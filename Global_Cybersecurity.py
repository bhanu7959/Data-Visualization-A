import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import FuncFormatter
from tabulate import tabulate

import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)
warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=UserWarning)

# Loading data
df = pd.read_csv('Global_Cybersecurity_Threats_2015-2024.csv')

# Data cleaning
df['Financial Loss (in Million $)'] = pd.to_numeric(df['Financial Loss (in Million $)'], errors='coerce')
df['Number of Affected Users'] = pd.to_numeric(df['Number of Affected Users'], errors='coerce')
df['Incident Resolution Time (in Hours)'] = pd.to_numeric(df['Incident Resolution Time (in Hours)'], errors='coerce')

# Helper function for formatting
def millions(x, pos):
    return f'{x/1e6:.1f}M'
def thousands(x, pos):
    return f'{x/1e3:.0f}K'
millions_formatter = FuncFormatter(millions)
thousands_formatter = FuncFormatter(thousands)

# =============================================
# TABLE 1: Top 10 Countries by Number of Attacks
# =============================================
country_counts = df['Country'].value_counts().head(10).reset_index()
country_counts.columns = ['Country', 'Number of Attacks']
country_counts['Rank'] = range(1, len(country_counts)+1)
country_counts = country_counts[['Rank', 'Country', 'Number of Attacks']]
print("\nTABLE 1: Top 10 Countries by Number of Cyber Attacks (2015-2024)")
print(tabulate(country_counts, headers='keys', tablefmt='pretty', showindex=False))

# ===================================================
# TABLE 2: Total Financial Loss by Attack Type
# ===================================================
financial_impact = df.groupby('Attack Type')['Financial Loss (in Million $)'].sum().sort_values(ascending=False).reset_index()
financial_impact.columns = ['Attack Type', 'Total Financial Loss (Million USD)']
financial_impact['Total Financial Loss (Million USD)'] = financial_impact['Total Financial Loss (Million USD)'].round(2)
financial_impact['Rank'] = range(1, len(financial_impact)+1)
financial_impact = financial_impact[['Rank', 'Attack Type', 'Total Financial Loss (Million USD)']]
print("\nTABLE 2: Total Financial Loss by Attack Type (2015-2024)")
print(tabulate(financial_impact, headers='keys', tablefmt='pretty', showindex=False))

# 1. Annual Trend of Cyber Attacks
plt.figure(figsize=(14, 7))
annual_trend = df.groupby('Year').size()
annual_trend.plot(kind='bar', color='skyblue')
plt.title('Annual Trend of Cyber Attacks (2015-2024)', fontsize=16)
plt.xlabel('Year', fontsize=14)
plt.ylabel('Number of Attacks', fontsize=14)
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('Annual_Trend_of_Cyber_Attacks.png')
plt.show()

# 2. Distribution of Attack Types
plt.figure(figsize=(14, 7))
attack_types = df['Attack Type'].value_counts()
attack_types.plot(kind='pie', autopct='%1.1f%%', startangle=90, 
                 colors=['gold', 'yellowgreen', 'lightcoral', 'lightskyblue', 'orange', 'pink'])
plt.title('Distribution of Cyber Attack Types (2015-2024)', fontsize=16)
plt.ylabel('')
plt.tight_layout()
plt.savefig('Distribution_of_Attack_Types.png')
plt.show()

# 3. Top Targeted Industries
plt.figure(figsize=(14, 7))
top_industries = df['Target Industry'].value_counts().head(10)
sns.barplot(x=top_industries.values, y=top_industries.index, palette='viridis')
plt.title('Top 10 Targeted Industries by Cyber Attacks (2015-2024)', fontsize=16)
plt.xlabel('Number of Attacks', fontsize=14)
plt.ylabel('Industry', fontsize=14)
plt.grid(axis='x', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('Top_Targeted_Industries.png')
plt.show()

# 4. Attack Sources Distribution
plt.figure(figsize=(14, 7))
attack_sources = df['Attack Source'].value_counts()
attack_sources.plot(kind='pie', autopct='%1.1f%%', startangle=90,
                   colors=['lightblue', 'lightgreen', 'pink', 'gold', 'orange'])
plt.title('Distribution of Cyber Attack Sources (2015-2024)', fontsize=16)
plt.ylabel('')
plt.tight_layout()
plt.savefig('Attack_Sources_Distribution.png')
plt.show()

# 5. Top Security Vulnerabilities
plt.figure(figsize=(14, 7))
vulnerabilities = df['Security Vulnerability Type'].value_counts().head(10)
sns.barplot(x=vulnerabilities.values, y=vulnerabilities.index, palette='rocket')
plt.title('Top 10 Security Vulnerabilities Exploited (2015-2024)', fontsize=16)
plt.xlabel('Number of Attacks', fontsize=14)
plt.ylabel('Vulnerability Type', fontsize=14)
plt.grid(axis='x', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('Top_Security_Vulnerabilities.png')
plt.show()

# 6. Defense Mechanisms Used
plt.figure(figsize=(14, 7))
defenses = df['Defense Mechanism Used'].value_counts()
defenses.plot(kind='bar', color='cornflowerblue')
plt.title('Common Defense Mechanisms Against Cyber Attacks (2015-2024)', fontsize=16)
plt.xlabel('Defense Mechanism', fontsize=14)
plt.ylabel('Count', fontsize=14)
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('Defense_Mechanisms_Used.png')
plt.show()

# 7. Resolution Time by Attack Type
plt.figure(figsize=(14, 7))
resolution_time = df.groupby('Attack Type')['Incident Resolution Time (in Hours)'].mean().sort_values(ascending=False)
resolution_time.plot(kind='bar', color='salmon')
plt.title('Average Incident Resolution Time by Attack Type (2015-2024)', fontsize=16)
plt.xlabel('Attack Type', fontsize=14)
plt.ylabel('Average Resolution Time (Hours)', fontsize=14)
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('Resolution_Time_by_Attack_Type.png')
plt.show()

# 8. Financial Loss vs Affected Users
plt.figure(figsize=(14, 7))
sns.scatterplot(data=df, x='Number of Affected Users', y='Financial Loss (in Million $)', 
                hue='Attack Type', size='Incident Resolution Time (in Hours)', sizes=(20, 200), alpha=0.7)
plt.title('Financial Loss vs Affected Users by Attack Type (2015-2024)', fontsize=16)
plt.xlabel('Number of Affected Users', fontsize=14)
plt.ylabel('Financial Loss (in Million USD)', fontsize=14)
plt.gca().xaxis.set_major_formatter(millions_formatter)
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.grid(True, linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('Financial_Loss_vs_Affected_Users.png')
plt.show()

# 9. Yearly Financial Loss Trend
plt.figure(figsize=(14, 7))
yearly_loss = df.groupby('Year')['Financial Loss (in Million $)'].sum()
yearly_loss.plot(kind='line', marker='o', color='royalblue', linewidth=2.5)
plt.title('Yearly Trend of Financial Loss from Cyber Attacks (2015-2024)', fontsize=16)
plt.xlabel('Year', fontsize=14)
plt.ylabel('Financial Loss (in Million USD)', fontsize=14)
plt.grid(True, linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('Yearly_Financial_Loss_Trend.png')
plt.show()

# 10. Heatmap: Attack Types by Target Industry
plt.figure(figsize=(14, 10))
cross_tab = pd.crosstab(df['Target Industry'], df['Attack Type'])
sns.heatmap(cross_tab, cmap='YlOrRd', annot=True, fmt='d', linewidths=.5)
plt.title('Heatmap of Attack Types by Target Industry (2015-2024)', fontsize=16)
plt.xlabel('Attack Type', fontsize=14)
plt.ylabel('Target Industry', fontsize=14)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('Heatmap_of_Attack_Types_by_Target_Industry.png')
plt.show()

# 11. Boxplot of Financial Loss by Country (Top 10)
plt.figure(figsize=(14, 7))
top_countries = df['Country'].value_counts().head(10).index
top_countries_data = df[df['Country'].isin(top_countries)]
sns.boxplot(data=top_countries_data, x='Country', y='Financial Loss (in Million $)', palette='Set3')
plt.title('Distribution of Financial Loss by Country (Top 10 Most Attacked)', fontsize=16)
plt.xlabel('Country', fontsize=14)
plt.ylabel('Financial Loss (in Million USD)', fontsize=14)
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('Boxplot_of_Financial_Loss_by_Country.png')
plt.show()

# 12. Correlation Matrix
plt.figure(figsize=(10, 8))
numeric_df = df[['Financial Loss (in Million $)', 'Number of Affected Users', 'Incident Resolution Time (in Hours)']]
corr = numeric_df.corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', center=0)
plt.title('Correlation Matrix of Numerical Variables', fontsize=16)
plt.tight_layout()
plt.savefig('Correlation_Matrix.png')
plt.show()

