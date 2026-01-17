import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set aesthetic style
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams['figure.figsize'] = (12, 8)

def load_data(file_path):
    print(f"Loading data from {file_path}...")
    df = pd.read_csv(file_path)
    # Basic cleaning
    df['types'] = df['types'].str.split(', ')
    df['primary_type'] = df['types'].apply(lambda x: x[0])
    df['secondary_type'] = df['types'].apply(lambda x: x[1] if len(x) > 1 else 'None')
    
    # Create base_total
    stats_cols = ['hp', 'attack', 'defense', 'special_attack', 'special_defense', 'speed']
    df['base_total'] = df[stats_cols].sum(axis=1)
    
    return df

def run_eda(df, output_dir='plots'):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    print("Running EDA...")
    
    # 1. Distribution of Primary Types
    plt.figure()
    sns.countplot(y='primary_type', data=df, order=df['primary_type'].value_counts().index)
    plt.title('Distribution of Pokémon by Primary Type')
    plt.tight_layout()
    plt.savefig(f'{output_dir}/type_distribution.png')
    
    # 2. Base Total Distribution: Legendary vs Non-Legendary
    plt.figure()
    sns.histplot(data=df, x='base_total', hue='is_legendary', kde=True, bins=30, multiple="stack")
    plt.title('Distribution of Base Stat Total (Legendary vs Non-Legendary)')
    plt.tight_layout()
    plt.savefig(f'{output_dir}/base_total_dist.png')
    
    # 3. Correlation Heatmap of Stats
    plt.figure()
    stats_cols = ['hp', 'attack', 'defense', 'special_attack', 'special_defense', 'speed', 'base_total', 'height', 'weight']
    corr = df[stats_cols].corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Correlation Heatmap of Pokémon Stats')
    plt.tight_layout()
    plt.savefig(f'{output_dir}/stat_correlation.png')
    
    # 4. Stat Boxplots by Generation
    plt.figure()
    sns.boxplot(x='generation', y='base_total', data=df)
    plt.xticks(rotation=45)
    plt.title('Base Stat Total Distribution by Generation')
    plt.tight_layout()
    plt.savefig(f'{output_dir}/gen_distribution.png')

    print(f"EDA complete. Plots saved to '{output_dir}/' directory.")

if __name__ == "__main__":
    csv_path = 'pokemon_gen9.csv'
    if os.path.exists(csv_path):
        pokemon_df = load_data(csv_path)
        run_eda(pokemon_df)
    else:
        print(f"Error: {csv_path} not found.")
