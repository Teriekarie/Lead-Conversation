import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns

print("Starting visualization creation...")

# Load cleaned data
print("Loading data...")
df_clean = pd.read_csv('cleaned_lead_data.csv')
print(f"Data loaded. Shape: {df_clean.shape}")
print(f"Columns: {list(df_clean.columns[:5])}...")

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

def create_source_performance_chart(df):
    """Create lead source performance comparison"""
    # Group by lead source and calculate key metrics
    source_perf = df.groupby('Lead Source').agg({
        'Lead Posted #': 'sum',
        'Approved Conv Total': 'sum'
    }).reset_index()

    source_perf['Conversion Rate'] = source_perf['Approved Conv Total'] / source_perf['Lead Posted #']
    source_perf = source_perf.sort_values('Conversion Rate', ascending=True).tail(10)  # Top 10

    fig, ax = plt.subplots(figsize=(12, 8))

    # Create horizontal bar chart
    bars = ax.barh(source_perf['Lead Source'], source_perf['Conversion Rate']*100,
                   color='skyblue', alpha=0.7)

    ax.set_title('Top 10 Lead Sources by Conversion Rate', fontsize=16, fontweight='bold')
    ax.set_xlabel('Conversion Rate (%)')
    ax.grid(axis='x', alpha=0.3)

    # Add value labels
    for bar in bars:
        width = bar.get_width()
        ax.text(width + 0.1, bar.get_y() + bar.get_height()/2,
                f'{width:.1f}%', ha='left', va='center', fontweight='bold')

    plt.tight_layout()
    plt.savefig('lead_source_performance.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Lead source performance chart saved as 'lead_source_performance.png'")

def create_bottleneck_analysis_chart(df):
    """Create bottleneck analysis visualization"""
    # Calculate bottleneck metrics
    total_leads = df['Lead Posted #'].sum()
    disqualified = df['DQ (AGT) #'].sum()
    wrong_numbers = df['WNO (AGT) #'].sum()
    dnc = df['DNC (AGT) #'].sum()
    workable = df['Workable #'].sum()
    conversions = df['Approved Conv Total'].sum()

    bottlenecks = {
        'Category': ['Total Leads', 'Disqualified', 'Wrong Numbers', 'Do Not Call', 'Workable', 'Conversions'],
        'Count': [total_leads, disqualified, wrong_numbers, dnc, workable, conversions]
    }

    fig, ax = plt.subplots(figsize=(12, 8))

    # Create waterfall chart effect
    colors = ['#FF6B6B', '#FF8E53', '#FF8E53', '#FF8E53', '#4ECDC4', '#96CEB4']
    bars = ax.bar(bottlenecks['Category'], bottlenecks['Count'], color=colors, alpha=0.7)

    ax.set_title('Lead Conversion Bottleneck Analysis', fontsize=16, fontweight='bold')
    ax.set_ylabel('Number of Leads')
    ax.grid(axis='y', alpha=0.3)

    # Rotate x-axis labels
    plt.xticks(rotation=45, ha='right')

    # Add value labels
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + max(bottlenecks['Count'])*0.01,
                f'{int(height):,}', ha='center', va='bottom', fontweight='bold')

    plt.tight_layout()
    plt.savefig('bottleneck_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Bottleneck analysis chart saved as 'bottleneck_analysis.png'")

# Generate all visualizations
print("Generating visualizations...")

try:
    create_conversion_funnel_chart(df_clean)
except Exception as e:
    print(f"Error creating funnel chart: {e}")

try:
    create_source_performance_chart(df_clean)
except Exception as e:
    print(f"Error creating source performance chart: {e}")

try:
    create_bottleneck_analysis_chart(df_clean)
except Exception as e:
    print(f"Error creating bottleneck chart: {e}")

print("Visualization generation complete!")