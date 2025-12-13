"""
Visualization for Hit Rate Results

Creates multiple visualizations to analyze the hit rate performance across currency pairs.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from hit_rate import calculate_hit_rate

def visualize_hit_rates(start_date=None, end_date=None):
    # Read the hit rate results
    df = pd.read_csv('hit_rate_results.csv')
    
    # Remove the OVERALL row if present
    df = df[df['Pair'] != 'OVERALL']
    
    # Extract base and quote currencies
    df[['Base', 'Quote']] = df['Pair'].str.split('/', expand=True)
    
    # Set style
    sns.set_style("whitegrid")
    
    # Create comprehensive figure
    fig = plt.figure(figsize=(18, 12))
    
    # 1. Bar chart of all pairs sorted by hit rate
    ax1 = plt.subplot(2, 3, 1)
    df_sorted = df.sort_values('Hit Rate (%)', ascending=True)
    colors = ['red' if x < 45 else 'orange' if x < 50 else 'lightgreen' if x < 55 else 'green' 
              for x in df_sorted['Hit Rate (%)']]
    ax1.barh(range(len(df_sorted)), df_sorted['Hit Rate (%)'], color=colors, alpha=0.7, edgecolor='black')
    ax1.axvline(x=50, color='red', linestyle='--', linewidth=2, label='50% baseline')
    ax1.set_yticks(range(len(df_sorted)))
    ax1.set_yticklabels(df_sorted['Pair'], fontsize=7)
    ax1.set_xlabel('Hit Rate (%)', fontsize=11)
    ax1.set_title('Hit Rate by Currency Pair (Sorted)', fontsize=12, fontweight='bold')
    ax1.legend()
    ax1.grid(axis='x', alpha=0.3)
    
    # 2. Box plot by base currency
    ax2 = plt.subplot(2, 3, 2)
    base_order = df.groupby('Base')['Hit Rate (%)'].mean().sort_values(ascending=False).index
    sns.boxplot(data=df, y='Base', x='Hit Rate (%)', order=base_order, 
                palette='RdYlGn', ax=ax2)
    ax2.axvline(x=50, color='red', linestyle='--', linewidth=2, label='50% baseline')
    ax2.set_xlabel('Hit Rate (%)', fontsize=11)
    ax2.set_ylabel('Base Currency', fontsize=11)
    ax2.set_title('Hit Rate Distribution by Base Currency', fontsize=12, fontweight='bold')
    ax2.legend()
    ax2.grid(axis='x', alpha=0.3)
    
    # 3. Box plot by quote currency
    ax3 = plt.subplot(2, 3, 3)
    quote_order = df.groupby('Quote')['Hit Rate (%)'].mean().sort_values(ascending=False).index
    sns.boxplot(data=df, y='Quote', x='Hit Rate (%)', order=quote_order,
                palette='RdYlGn', ax=ax3)
    ax3.axvline(x=50, color='red', linestyle='--', linewidth=2, label='50% baseline')
    ax3.set_xlabel('Hit Rate (%)', fontsize=11)
    ax3.set_ylabel('Quote Currency', fontsize=11)
    ax3.set_title('Hit Rate Distribution by Quote Currency', fontsize=12, fontweight='bold')
    ax3.legend()
    ax3.grid(axis='x', alpha=0.3)
    
    # 4. Histogram of hit rates
    ax4 = plt.subplot(2, 3, 4)
    n, bins, patches = ax4.hist(df['Hit Rate (%)'], bins=20, edgecolor='black', alpha=0.7)
    for i, patch in enumerate(patches):
        if bins[i] < 45:
            patch.set_facecolor('red')
        elif bins[i] < 50:
            patch.set_facecolor('orange')
        elif bins[i] < 55:
            patch.set_facecolor('yellow')
        else:
            patch.set_facecolor('green')
    ax4.axvline(x=50, color='red', linestyle='--', linewidth=2, label='50% baseline')
    ax4.axvline(x=df['Hit Rate (%)'].mean(), color='blue', linestyle='-', 
                linewidth=2, label=f"Mean: {df['Hit Rate (%)'].mean():.2f}%")
    ax4.set_xlabel('Hit Rate (%)', fontsize=11)
    ax4.set_ylabel('Frequency', fontsize=11)
    ax4.set_title('Distribution of Hit Rates', fontsize=12, fontweight='bold')
    ax4.legend()
    ax4.grid(axis='y', alpha=0.3)
    
    # 5. Scatter plot: Hits vs Non-Hits
    ax5 = plt.subplot(2, 3, 5)
    scatter = ax5.scatter(df['Hits'], df['Non-Hits'], 
                         c=df['Hit Rate (%)'], cmap='RdYlGn', 
                         s=100, alpha=0.7, edgecolors='black', vmin=42, vmax=58)
    max_val = max(df['Hits'].max(), df['Non-Hits'].max())
    ax5.plot([200, max_val], [200, max_val], 'r--', linewidth=2, label='Equal line (50%)')
    ax5.set_xlabel('Hits', fontsize=11)
    ax5.set_ylabel('Non-Hits', fontsize=11)
    ax5.set_title('Hits vs Non-Hits', fontsize=12, fontweight='bold')
    ax5.legend()
    ax5.grid(True, alpha=0.3)
    cbar = plt.colorbar(scatter, ax=ax5)
    cbar.set_label('Hit Rate (%)', rotation=270, labelpad=15)
    
    # 6. Performance statistics table
    ax6 = plt.subplot(2, 3, 6)
    ax6.axis('off')
    
    # Calculate statistics
    stats_data = [
        ['Overall Mean', f"{df['Hit Rate (%)'].mean():.2f}%"],
        ['Overall Median', f"{df['Hit Rate (%)'].median():.2f}%"],
        ['Std Deviation', f"{df['Hit Rate (%)'].std():.2f}%"],
        ['Min Hit Rate', f"{df['Hit Rate (%)'].min():.2f}%"],
        ['Max Hit Rate', f"{df['Hit Rate (%)'].max():.2f}%"],
        ['Pairs > 50%', f"{(df['Hit Rate (%)'] > 50).sum()} / {len(df)}"],
        ['Pairs > 55%', f"{(df['Hit Rate (%)'] > 55).sum()} / {len(df)}"],
        ['Best Pair', df.loc[df['Hit Rate (%)'].idxmax(), 'Pair']],
        ['Worst Pair', df.loc[df['Hit Rate (%)'].idxmin(), 'Pair']],
    ]
    
    table = ax6.table(cellText=stats_data, 
                     colLabels=['Metric', 'Value'],
                     cellLoc='left',
                     loc='center',
                     colWidths=[0.5, 0.5])
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 2)
    
    # Style header
    for i in range(2):
        table[(0, i)].set_facecolor('#4CAF50')
        table[(0, i)].set_text_props(weight='bold', color='white')
    
    # Alternate row colors
    for i in range(1, len(stats_data) + 1):
        for j in range(2):
            if i % 2 == 0:
                table[(i, j)].set_facecolor('#f0f0f0')
    
    ax6.set_title('Performance Statistics', fontsize=12, fontweight='bold', pad=20)
    
    # Create title with date range if provided
    if start_date and end_date:
        title = f'Hit Rate Analysis - Currency Pair Predictions\n{start_date} to {end_date}'
    else:
        title = 'Hit Rate Analysis - Currency Pair Predictions'
    
    plt.suptitle(title, fontsize=16, fontweight='bold', y=0.995)
    plt.tight_layout()
    
    # Save figure
    output_file = 'hit_rate_visualization.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"Visualization saved to {output_file}")
    
    # Print summary statistics
    print("\n" + "="*60)
    print("HIT RATE SUMMARY STATISTICS")
    print("="*60)
    print(f"Mean Hit Rate:         {df['Hit Rate (%)'].mean():.2f}%")
    print(f"Median Hit Rate:       {df['Hit Rate (%)'].median():.2f}%")
    print(f"Standard Deviation:    {df['Hit Rate (%)'].std():.2f}%")
    print(f"Min Hit Rate:          {df['Hit Rate (%)'].min():.2f}% ({df.loc[df['Hit Rate (%)'].idxmin(), 'Pair']})")
    print(f"Max Hit Rate:          {df['Hit Rate (%)'].max():.2f}% ({df.loc[df['Hit Rate (%)'].idxmax(), 'Pair']})")
    print(f"Pairs above 50%:       {(df['Hit Rate (%)'] > 50).sum()} out of {len(df)}")
    print(f"Pairs above 55%:       {(df['Hit Rate (%)'] > 55).sum()} out of {len(df)}")
    print("="*60)
    
    print("\nTop 5 Performers:")
    top5 = df.nlargest(5, 'Hit Rate (%)')[['Pair', 'Hit Rate (%)', 'Hits', 'Total']]
    print(top5.to_string(index=False))
    
    print("\nBottom 5 Performers:")
    bottom5 = df.nsmallest(5, 'Hit Rate (%)')[['Pair', 'Hit Rate (%)', 'Hits', 'Total']]
    print(bottom5.to_string(index=False))
    
    print("\nAverage Hit Rate by Base Currency:")
    base_stats = df.groupby('Base')['Hit Rate (%)'].agg(['mean', 'std', 'count']).round(2)
    base_stats = base_stats.sort_values('mean', ascending=False)
    print(base_stats.to_string())
    
    print("\nAverage Hit Rate by Quote Currency:")
    quote_stats = df.groupby('Quote')['Hit Rate (%)'].agg(['mean', 'std', 'count']).round(2)
    quote_stats = quote_stats.sort_values('mean', ascending=False)
    print(quote_stats.to_string())
    
    plt.show()

if __name__ == "__main__":
    calculate_hit_rate()
    visualize_hit_rates()
