import pandas as pd
import numpy as np

print("Loading cleaned data...")
# Load the cleaned data
df_clean = pd.read_csv('cleaned_lead_data.csv')
print(f"Data loaded successfully. Shape: {df_clean.shape}")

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

# Perform analyses
source_analysis = analyze_by_dimension(df_clean, 'Lead Source')
carrier_analysis = analyze_by_dimension(df_clean, 'Carrier')
gender_analysis = analyze_by_dimension(df_clean, 'Gender')

# Calculate correlations
engagement_cols = ['Hu Ans %', 'Interested %', 'Product Check %', 'Attorney Check %', 'Health Qual %']
correlations = {}
for col in engagement_cols:
    corr = df_clean['Approved Conv %'].corr(df_clean[col])
    correlations[col] = corr

# Generate comprehensive report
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

# Generate the report
create_recommendations_report(df_clean, source_analysis, correlations)