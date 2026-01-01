"""
Script to generate sample outputs for three cities and save them to files.
"""

import pandas as pd
from ranker import rank_weekend_destinations


def save_sample_outputs():
    """
    Generate and save sample outputs for three different cities.
    """
    cities = ['Delhi', 'Bangalore', 'Mumbai']
    
    for city in cities:
        ranked = rank_weekend_destinations(city)
        
        if ranked is not None:
            # Save to CSV
            output_file = f'sample_output_{city.lower()}.csv'
            ranked.to_csv(output_file, index=False)
            print(f"Saved output for {city} to {output_file}")
            
            # Save to text file with formatting
            txt_file = f'sample_output_{city.lower()}.txt'
            with open(txt_file, 'w', encoding='utf-8') as f:
                f.write(f"\n{'='*70}\n")
                f.write(f"  WEEKEND GETAWAY RANKINGS FOR: {city.upper()}\n")
                f.write(f"{'='*70}\n\n")
                f.write(f"{'Rank':<6} {'Destination':<20} {'Distance':<12} {'Rating':<10} {'Popularity':<12} {'Score':<10}\n")
                f.write(f"{'-'*70}\n")
                
                for idx, row in ranked.iterrows():
                    f.write(f"{idx:<6} {row['destination']:<20} {row['distance_km']:<5} km     "
                           f"{row['rating']:<10.1f} {row['popularity']:<12.0f} {row['score']:<10.4f}\n")
                
                f.write(f"{'='*70}\n")
            
            print(f"Saved formatted output for {city} to {txt_file}\n")


if __name__ == "__main__":
    print("Generating sample outputs for three cities...\n")
    save_sample_outputs()
    print("\nAll sample outputs generated successfully!")

