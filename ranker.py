"""
Weekend Getaway Ranker
A recommendation engine for local travel based on distance, rating, and popularity.
"""

import pandas as pd
import sys


def normalize_score(value, min_val, max_val, reverse=False):
    """
    Normalize a value to a 0-1 scale.
    If reverse=True, higher values get lower scores (e.g., for distance).
    """
    if max_val == min_val:
        return 0.5
    
    normalized = (value - min_val) / (max_val - min_val)
    
    if reverse:
        return 1 - normalized
    
    return normalized


def calculate_score(row, distance_weight=0.35, rating_weight=0.35, popularity_weight=0.30):
    """
    Calculate a composite score for a destination.
    
    Weights can be adjusted:
    - distance_weight: Higher weight means shorter distances are preferred
    - rating_weight: Higher weight means better ratings are preferred
    - popularity_weight: Higher weight means more popular destinations are preferred
    """
    distance_score = normalize_score(
        row['distance_km'], 
        row['min_distance'], 
        row['max_distance'], 
        reverse=True  # Shorter distance is better
    )
    
    rating_score = normalize_score(
        row['rating'], 
        row['min_rating'], 
        row['max_rating'], 
        reverse=False  # Higher rating is better
    )
    
    popularity_score = normalize_score(
        row['popularity'], 
        row['min_popularity'], 
        row['max_popularity'], 
        reverse=False  # Higher popularity is better
    )
    
    composite_score = (
        distance_score * distance_weight +
        rating_score * rating_weight +
        popularity_score * popularity_weight
    )
    
    return composite_score


def rank_weekend_destinations(source_city, dataset_path='dataset.csv', top_n=10):
    """
    Rank weekend destinations for a given source city.
    
    Parameters:
    -----------
    source_city : str
        The source city name
    dataset_path : str
        Path to the CSV dataset
    top_n : int
        Number of top destinations to return
    
    Returns:
    --------
    pandas.DataFrame
        Ranked destinations with scores
    """
    try:
        # Load the dataset
        df = pd.read_csv(dataset_path)
        
        # Filter destinations for the given source city
        city_data = df[df['source_city'].str.lower() == source_city.lower()].copy()
        
        if city_data.empty:
            print(f"\n❌ No destinations found for source city: {source_city}")
            print(f"\nAvailable source cities in dataset:")
            available_cities = df['source_city'].unique()
            for city in sorted(available_cities):
                print(f"  - {city}")
            return None
        
        # Calculate min/max values for normalization within the filtered data
        city_data['min_distance'] = city_data['distance_km'].min()
        city_data['max_distance'] = city_data['distance_km'].max()
        city_data['min_rating'] = city_data['rating'].min()
        city_data['max_rating'] = city_data['rating'].max()
        city_data['min_popularity'] = city_data['popularity'].min()
        city_data['max_popularity'] = city_data['popularity'].max()
        
        # Calculate composite scores
        city_data['score'] = city_data.apply(calculate_score, axis=1)
        
        # Sort by score (descending) and select top N
        ranked_destinations = city_data.nlargest(top_n, 'score')
        
        # Select relevant columns for output
        result = ranked_destinations[[
            'destination', 
            'distance_km', 
            'rating', 
            'popularity', 
            'score'
        ]].copy()
        
        # Round score for readability
        result['score'] = result['score'].round(4)
        
        # Reset index
        result.reset_index(drop=True, inplace=True)
        result.index = result.index + 1  # Start ranking from 1
        
        return result
    
    except FileNotFoundError:
        print(f"❌ Error: Dataset file '{dataset_path}' not found!")
        return None
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return None


def display_results(source_city, ranked_df):
    """
    Display the ranked results in a formatted way.
    """
    if ranked_df is None or ranked_df.empty:
        return
    
    print(f"\n{'='*70}")
    print(f"  WEEKEND GETAWAY RANKINGS FOR: {source_city.upper()}")
    print(f"{'='*70}\n")
    print(f"{'Rank':<6} {'Destination':<20} {'Distance':<12} {'Rating':<10} {'Popularity':<12} {'Score':<10}")
    print(f"{'-'*70}")
    
    for idx, row in ranked_df.iterrows():
        print(f"{idx:<6} {row['destination']:<20} {row['distance_km']:<5} km     "
              f"{row['rating']:<10.1f} {row['popularity']:<12.0f} {row['score']:<10.4f}")
    
    print(f"{'='*70}\n")


def main():
    """
    Main function to run the Weekend Getaway Ranker.
    """
    print("\n" + "="*70)
    print("  WEEKEND GETAWAY RANKER - India's Must-See Places")
    print("="*70)
    
    # If source city provided as command line argument
    if len(sys.argv) > 1:
        source_city = ' '.join(sys.argv[1:])
    else:
        # Interactive mode
        print("\nEnter the source city name (or press Enter to see examples):")
        source_city = input("Source City: ").strip()
        
        if not source_city:
            print("\nRunning sample outputs for three cities...\n")
            # Run examples for three cities
            sample_cities = ['Delhi', 'Bangalore', 'Mumbai']
            for city in sample_cities:
                ranked = rank_weekend_destinations(city)
                display_results(city, ranked)
            return
    
    # Rank destinations for the given source city
    ranked = rank_weekend_destinations(source_city)
    display_results(source_city, ranked)


if __name__ == "__main__":
    main()
