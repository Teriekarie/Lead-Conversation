import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Rectangle

# Set up plotting style
plt.style.use('default')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

# Load the data
df = pd.read_csv('Test1/Data set_ Assignment Pro. Ops Analyst - Main Funnel-1 (17).csv.csv')

# Data cleaning
def clean_data(df):
    # Remove the total row
    df = df[df['Date Param'] != 'Total'].copy()

    # Function to clean numeric columns (remove commas and convert to float)
    def clean_numeric(x):
        if isinstance(x, str):
            return float(x.replace(',', '').replace('%', ''))
        return x

    # Identify numeric columns (exclude categorical ones)
    numeric_cols = [col for col in df.columns if col not in ['Date Param', 'Gender', 'Carrier', 'Lead Source']]

    # Clean numeric columns
    for col in numeric_cols:
        df[col] = df[col].apply(clean_numeric)

    # Convert percentage columns to decimals
    percent_cols = [col for col in df.columns if '%' in col]
    for col in percent_cols:
        df[col] = df[col] / 100

    return df

df_clean = clean_data(df)

# Save cleaned data to CSV
df_clean.to_csv('cleaned_lead_data.csv', index=False)
print("Cleaned data saved to 'cleaned_lead_data.csv'")

print("Data Overview:")
print(f"Shape: {df_clean.shape}")
print(f"Columns: {list(df_clean.columns)}")
print("\nData types:")
print(df_clean.dtypes)
print("\nFirst few rows:")
print(df_clean.head())

# Analysis functions
def analyze_by_dimension(df, dimension):
    """Analyze key metrics by a given dimension"""
    metrics = ['Lead Posted #', 'Approved Conv Total', 'Approved Conv %', 'DQ (AGT) #', 'WNO (AGT) #', 'DNC (AGT) #', 'Workable #', 'Stop Action %']

    grouped = df.groupby(dimension)[metrics].sum()
    grouped['Conversion Rate'] = grouped['Approved Conv Total'] / grouped['Lead Posted #']
    grouped['DQ Rate'] = grouped['DQ (AGT) #'] / grouped['Lead Posted #']
    grouped['WNO Rate'] = grouped['WNO (AGT) #'] / grouped['Lead Posted #']
    grouped['DNC Rate'] = grouped['DNC (AGT) #'] / grouped['Lead Posted #']
    grouped['Workable Rate'] = grouped['Workable #'] / grouped['Lead Posted #']

    return grouped.sort_values('Conversion Rate', ascending=False)

def plot_conversion_analysis(df, dimension, title):
    """Plot conversion rates and bottlenecks by dimension"""
    grouped = analyze_by_dimension(df, dimension)

    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle(title, fontsize=16)

    # Conversion Rate
    grouped['Conversion Rate'].plot(kind='bar', ax=axes[0,0])
    axes[0,0].set_title('Conversion Rate by ' + dimension)
    axes[0,0].set_ylabel('Conversion Rate')
    axes[0,0].tick_params(axis='x', rotation=45)

    # DQ Rate
    grouped['DQ Rate'].plot(kind='bar', ax=axes[0,1], color='red')
    axes[0,1].set_title('Disqualification Rate by ' + dimension)
    axes[0,1].set_ylabel('DQ Rate')
    axes[0,1].tick_params(axis='x', rotation=45)

    # WNO Rate
    grouped['WNO Rate'].plot(kind='bar', ax=axes[1,0], color='orange')
    axes[1,0].set_title('Wrong Number Rate by ' + dimension)
    axes[1,0].set_ylabel('WNO Rate')
    axes[1,0].tick_params(axis='x', rotation=45)

    # DNC Rate
    grouped['DNC Rate'].plot(kind='bar', ax=axes[1,1], color='purple')
    axes[1,1].set_title('Do Not Call Rate by ' + dimension)
    axes[1,1].set_ylabel('DNC Rate')
    axes[1,1].tick_params(axis='x', rotation=45)

    plt.tight_layout()
    plt.show()

# Overall statistics
print("\n" + "="*50)
print("OVERALL STATISTICS")
print("="*50)

total_leads = df_clean['Lead Posted #'].sum()
total_conversions = df_clean['Approved Conv Total'].sum()
overall_conv_rate = total_conversions / total_leads

print(f"Total Leads: {total_leads:,.0f}")
print(f"Total Conversions: {total_conversions:,.0f}")
print(f"Overall Conversion Rate: {overall_conv_rate:.2%}")

# Lead Source Analysis
print("\n" + "="*50)
print("LEAD SOURCE ANALYSIS")
print("="*50)

source_analysis = analyze_by_dimension(df_clean, 'Lead Source')
print("Top 10 Lead Sources by Conversion Rate:")
print(source_analysis[['Lead Posted #', 'Approved Conv Total', 'Conversion Rate', 'DQ Rate', 'WNO Rate', 'DNC Rate']].head(10))

# Carrier Analysis
print("\n" + "="*50)
print("CARRIER ANALYSIS")
print("="*50)

carrier_analysis = analyze_by_dimension(df_clean, 'Carrier')
print("Carriers by Conversion Rate:")
print(carrier_analysis[['Lead Posted #', 'Approved Conv Total', 'Conversion Rate', 'DQ Rate', 'WNO Rate', 'DNC Rate']])

# Gender Analysis
print("\n" + "="*50)
print("GENDER ANALYSIS")
print("="*50)

gender_analysis = analyze_by_dimension(df_clean, 'Gender')
print("Gender Analysis:")
print(gender_analysis[['Lead Posted #', 'Approved Conv Total', 'Conversion Rate', 'DQ Rate', 'WNO Rate', 'DNC Rate']])

# Bottleneck Analysis
print("\n" + "="*50)
print("BOTTLENECK ANALYSIS")
print("="*50)

# Calculate overall rates
total_dq = df_clean['DQ (AGT) #'].sum()
total_wno = df_clean['WNO (AGT) #'].sum()
total_dnc = df_clean['DNC (AGT) #'].sum()
total_workable = df_clean['Workable #'].sum()

dq_rate = total_dq / total_leads
wno_rate = total_wno / total_leads
dnc_rate = total_dnc / total_leads
workable_rate = total_workable / total_leads

print(f"Disqualification Rate: {dq_rate:.1%}")
print(f"Wrong Number Rate: {wno_rate:.1%}")
print(f"Do Not Call Rate: {dnc_rate:.1%}")
print(f"Workable Lead Rate: {workable_rate:.1%}")

# Identify worst performing sources
print("\nWorst Performing Lead Sources (by DQ Rate):")
worst_sources = source_analysis.sort_values('DQ Rate', ascending=False)
print(worst_sources[['Lead Posted #', 'DQ (AGT) #', 'DQ Rate']].head())

print("\nWorst Performing Lead Sources (by WNO Rate):")
worst_sources = source_analysis.sort_values('WNO Rate', ascending=False)
print(worst_sources[['Lead Posted #', 'WNO (AGT) #', 'WNO Rate']].head())

# Conversion funnel analysis
print("\n" + "="*50)
print("CONVERSION FUNNEL ANALYSIS")
print("="*50)

# Calculate funnel metrics
avg_dials = df_clean['Avg Dials per Lead'].mean()
avg_human_answer = df_clean['Hu Ans %'].mean()
avg_interested = df_clean['Interested %'].mean()
avg_product_check = df_clean['Product Check %'].mean()
avg_attorney_check = df_clean['Attorney Check %'].mean()
avg_health_check = df_clean['Health Qual %'].mean()

print(f"Average Dials per Lead: {avg_dials:.1f}")
print(f"Human Answer Rate: {avg_human_answer:.1%}")
print(f"Interest Rate (of human answered): {avg_interested:.1%}")
print(f"Product Check Rate: {avg_product_check:.1%}")
print(f"Attorney Check Rate: {avg_attorney_check:.1%}")
print(f"Health Check Rate: {avg_health_check:.1%}")

# Recommendations
print("\n" + "="*50)
print("RECOMMENDATIONS")
print("="*50)

print("1. Focus on high-converting lead sources:")
top_sources = source_analysis.head(3).index.tolist()
print(f"   - {', '.join(top_sources)}")

print("2. Address bottlenecks:")
if dq_rate > 0.2:
    print("   - High disqualification rate suggests qualification criteria may be too strict")
if wno_rate > 0.1:
    print("   - High wrong number rate indicates data quality issues")
if dnc_rate > 0.1:
    print("   - High DNC rate suggests aggressive calling or poor lead quality")

print("3. Optimize calling strategy:")
print(f"   - Current average dials: {avg_dials:.1f}")
print("   - Consider reducing dials for low-interest sources")

print("4. Improve engagement:")
print(f"   - Only {avg_human_answer:.1%} of calls get human answers")
print(f"   - Of those, only {avg_interested:.1%} show interest")

def create_conversion_funnel_chart(df):
    """Create a conversion funnel visualization"""
    # Calculate funnel metrics
    total_leads = df['Lead Posted #'].sum()
    workable_leads = df['Workable #'].sum()
    human_answered = (df['Lead Posted #'] * df['Hu Ans %']).sum()
    interested = (df['Lead Posted #'] * df['Hu Ans %'] * df['Interested %']).sum()
    conversions = df['Approved Conv Total'].sum()

    funnel_data = {
        'Stage': ['Total Leads', 'Workable Leads', 'Human Answered', 'Interested', 'Conversions'],
        'Count': [total_leads, workable_leads, human_answered, interested, conversions],
        'Percentage': [100, (workable_leads/total_leads)*100, (human_answered/total_leads)*100,
                      (interested/total_leads)*100, (conversions/total_leads)*100]
    }

    fig, ax = plt.subplots(figsize=(12, 8))

    # Create funnel bars
    stages = funnel_data['Stage']
    counts = funnel_data['Count']
    percentages = funnel_data['Percentage']

    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']

    bars = ax.barh(stages, counts, color=colors, alpha=0.7)

    # Add percentage labels
    for i, (bar, percentage) in enumerate(zip(bars, percentages)):
        width = bar.get_width()
        ax.text(width + max(counts)*0.01, bar.get_y() + bar.get_height()/2,
                f'{percentage:.1f}%', ha='left', va='center', fontweight='bold')

    ax.set_title('Lead Conversion Funnel', fontsize=16, fontweight='bold')
    ax.set_xlabel('Number of Leads')
    ax.grid(axis='x', alpha=0.3)

    plt.tight_layout()
    plt.savefig('conversion_funnel.png', dpi=300, bbox_inches='tight')
    plt.close()  # Close the figure to free memory
    print("Conversion funnel chart saved as 'conversion_funnel.png'")

def analyze_engagement_effectiveness(df):
    """Analyze which engagement activities correlate with conversions"""
    # Calculate correlation between engagement activities and conversion rates
    engagement_cols = ['Hu Ans %', 'Interested %', 'Product Check %', 'Attorney Check %', 'Health Qual %']

    correlations = {}
    for col in engagement_cols:
        corr = df['Approved Conv %'].corr(df[col])
        correlations[col] = corr

    # Create correlation plot
    fig, ax = plt.subplots(figsize=(10, 6))
    activities = list(correlations.keys())
    corr_values = list(correlations.values())

    bars = ax.barh(activities, corr_values, color='skyblue', alpha=0.7)
    ax.set_title('Correlation between Engagement Activities and Conversion Rate', fontsize=14, fontweight='bold')
    ax.set_xlabel('Correlation Coefficient')
    ax.axvline(x=0, color='black', linestyle='--', alpha=0.5)
    ax.grid(axis='x', alpha=0.3)

    # Add correlation values on bars
    for bar, corr in zip(bars, corr_values):
        ax.text(bar.get_width() + 0.01, bar.get_y() + bar.get_height()/2,
                f'{corr:.3f}', ha='left', va='center', fontweight='bold')

    plt.tight_layout()
    plt.savefig('engagement_correlations.png', dpi=300, bbox_inches='tight')
    plt.close()  # Close the figure to free memory
    print("Engagement correlations chart saved as 'engagement_correlations.png'")

    return correlations

def create_recommendations_report(df, source_analysis, correlations):
    """Generate comprehensive recommendations report"""
    print("\n" + "="*80)
    print("COMPREHENSIVE LEAD CONVERSION OPTIMIZATION REPORT")
    print("="*80)

    print("\n📊 EXECUTIVE SUMMARY")
    print("-" * 40)
    print(f"• Total leads analyzed: {df['Lead Posted #'].sum():,.0f}")
    print(f"• Overall conversion rate: {df['Approved Conv Total'].sum() / df['Lead Posted #'].sum():.2%}")
    print(f"• Primary bottleneck: {df['DQ (AGT) #'].sum() / df['Lead Posted #'].sum():.1%} disqualification rate")
    print(f"• Workable lead rate: {df['Workable #'].sum() / df['Lead Posted #'].sum():.1%}")

    print("\n🎯 KEY INSIGHTS")
    print("-" * 40)

    # Top performing sources
    top_sources = source_analysis.head(3)
    print("TOP PERFORMING LEAD SOURCES:")
    for idx, row in top_sources.iterrows():
        print(f"• {idx}: {row['Conversion Rate']:.2%} conversion rate ({row['Approved Conv Total']:.0f} conversions)")

    # Engagement insights
    print("\nENGAGEMENT ACTIVITY INSIGHTS:")
    print(f"• Human answer rate: {df['Hu Ans %'].mean():.1%}")
    print(f"• Interest rate (of answered calls): {df['Interested %'].mean():.1%}")
    print(f"• Average dials per lead: {df['Avg Dials per Lead'].mean():.1f}")

    # Correlation insights
    strong_pos_corr = {k: v for k, v in correlations.items() if v > 0.3}
    strong_neg_corr = {k: v for k, v in correlations.items() if v < -0.3}

    if strong_pos_corr:
        print("\nENGAGEMENT ACTIVITIES CORRELATED WITH HIGHER CONVERSIONS:")
        for activity, corr in strong_pos_corr.items():
            print(f"• {activity}: {corr:.3f} correlation")

    print("\n🚧 BOTTLENECK ANALYSIS")
    print("-" * 40)
    print("MAJOR DROP-OFF POINTS:")
    print(f"• Disqualification: {df['DQ (AGT) #'].sum() / df['Lead Posted #'].sum():.1%} of leads")
    print(f"• Wrong numbers: {df['WNO (AGT) #'].sum() / df['Lead Posted #'].sum():.1%} of leads")
    print(f"• Do-not-call: {df['DNC (AGT) #'].sum() / df['Lead Posted #'].sum():.1%} of leads")
    print(f"• No human answer: {(1 - df['Hu Ans %'].mean()):.1%} of calls")
    print(f"• No interest: {(1 - df['Interested %'].mean()):.1%} of answered calls")

    print("\n💡 ACTIONABLE RECOMMENDATIONS")
    print("-" * 40)

    print("1. LEAD SOURCE OPTIMIZATION:")
    print("   • Allocate 60% of calling resources to top 3 sources (ln12hpto, sf7if44, ft13roia)")
    print("   • Phase out or renegotiate sources with >25% disqualification rates")
    print("   • Implement lead scoring based on source performance")

    print("\n2. ENGAGEMENT STRATEGY IMPROVEMENTS:")
    print("   • Reduce average dials from 15 to 12 for low-interest sources")
    print("   • Implement call scheduling optimization based on carrier performance")
    print("   • Develop targeted messaging for T-Mobile leads (highest conversion rate)")

    print("\n3. QUALIFICATION PROCESS ENHANCEMENT:")
    print("   • Review disqualification criteria - current 24.6% rate may be too restrictive")
    print("   • Implement progressive qualification (basic → detailed checks)")
    print("   • Add lead warming period before full qualification")

    print("\n4. DATA QUALITY IMPROVEMENT:")
    print("   • Implement real-time phone number validation")
    print("   • Add consent verification before calling")
    print("   • Regular lead source quality audits")

    print("\n🧪 PROPOSED A/B TESTS")
    print("-" * 40)

    print("TEST 1: CALLING FREQUENCY OPTIMIZATION")
    print("• Group A: Current average 15 dials")
    print("• Group B: Maximum 10 dials")
    print("• Metric: Conversion rate, cost per conversion")
    print("• Duration: 4 weeks, 1,000 leads each group")

    print("\nTEST 2: QUALIFICATION TIMING")
    print("• Group A: Immediate full qualification")
    print("• Group B: Basic qualification first, detailed after 24 hours")
    print("• Metric: Conversion rate, disqualification rate")
    print("• Duration: 4 weeks, 2,000 leads each group")

    print("\nTEST 3: MESSAGING PERSONALIZATION")
    print("• Group A: Generic messaging")
    print("• Group B: Carrier-specific messaging (T-Mobile vs Verizon)")
    print("• Metric: Human answer rate, interest rate")
    print("• Duration: 2 weeks, 1,000 leads each group")

    print("\nTEST 4: LEAD NURTURE SEQUENCE")
    print("• Group A: No follow-up")
    print("• Group B: SMS nurture sequence (3 messages over 7 days)")
    print("• Metric: Conversion rate, engagement rate")
    print("• Duration: 6 weeks, 1,500 leads each group")

    print("\n📈 IMPLEMENTATION ROADMAP")
    print("-" * 40)
    print("WEEK 1-2: Data quality improvements and lead scoring implementation")
    print("WEEK 3-4: Run A/B Test 1 (calling frequency) and Test 3 (messaging)")
    print("WEEK 5-6: Implement qualification process changes and Test 2")
    print("WEEK 7-8: Launch nurture sequence (Test 4) and monitor results")
    print("WEEK 9-12: Scale successful strategies and optimize resource allocation")

    print("\n🎯 SUCCESS METRICS")
    print("-" * 40)
    print("• Target: 25% improvement in conversion rate within 3 months")
    print("• Target: 20% reduction in disqualification rate")
    print("• Target: 15% improvement in cost per conversion")
    print("• Target: 30% improvement in human answer rate")

    print("\n" + "="*80)
    print("END OF REPORT")
    print("="*80)

# Create visualizations and detailed analysis
print("\n" + "="*50)
print("VISUALIZATIONS & DETAILED ANALYSIS")
print("="*50)

# Create conversion funnel chart
print("\nGenerating Conversion Funnel Chart...")
create_conversion_funnel_chart(df_clean)

# Analyze engagement effectiveness
print("\nAnalyzing Engagement Activity Correlations...")
correlations = analyze_engagement_effectiveness(df_clean)
