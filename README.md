# Weekend Getaway Ranker

A recommendation engine for local travel based on the Travel Dataset (India's Must-See Places). This project ranks top weekend destinations based on distance, rating, and popularity for a given source city.

## Project Overview

The Weekend Getaway Ranker uses a composite scoring algorithm that considers:
- **Distance** (35% weight): Shorter distances are preferred for weekend trips
- **Rating** (35% weight): Higher-rated destinations get better scores
- **Popularity** (30% weight): More popular destinations are ranked higher

The algorithm normalizes all three factors and combines them into a composite score, providing a balanced recommendation for weekend travel.

## Technologies

- **Python 3.x**
- **Pandas** (for data manipulation and analysis)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Weekend_Getaway_Ranker
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Run the script with a source city as an argument:

```bash
python ranker.py <Source City>
```

Example:
```bash
python ranker.py Delhi
python ranker.py Bangalore
python ranker.py Mumbai
```

### Interactive Mode

Run the script without arguments for interactive mode:
```bash
python ranker.py
```

Then enter the source city when prompted.

### Generate Sample Outputs

To generate sample outputs for three cities (Delhi, Bangalore, Mumbai):

```bash
python generate_sample_outputs.py
```

This will create both CSV and formatted text files for each city.

## Dataset

The dataset (`dataset.csv`) contains the following columns:
- `destination`: Name of the destination city/place
- `source_city`: The starting city
- `distance_km`: Distance in kilometers
- `rating`: Rating out of 5.0
- `popularity`: Popularity score (0-100)

## Algorithm Details

The ranking algorithm uses normalized scoring:

1. **Distance Normalization**: Shorter distances receive higher scores (reversed normalization)
2. **Rating Normalization**: Higher ratings receive higher scores
3. **Popularity Normalization**: Higher popularity receives higher scores

The composite score is calculated as:
```
Score = (Distance_Score × 0.35) + (Rating_Score × 0.35) + (Popularity_Score × 0.30)
```

The algorithm normalizes scores within the context of available destinations for each source city, ensuring fair comparisons.

## Sample Outputs

Sample outputs for three cities are included:
- `sample_output_delhi.csv` / `sample_output_delhi.txt`
- `sample_output_bangalore.csv` / `sample_output_bangalore.txt`
- `sample_output_mumbai.csv` / `sample_output_mumbai.txt`

### Example Output (Delhi):

```
======================================================================
  WEEKEND GETAWAY RANKINGS FOR: DELHI
======================================================================

Rank   Destination          Distance     Rating     Popularity   Score     
----------------------------------------------------------------------
1      Agra                 210   km     4.7        92           0.8771    
2      Jaipur               280   km     4.6        88           0.7175    
3      Manali               550   km     4.6        90           0.6795    
4      Goa                  1500  km     4.8        95           0.6500    
5      Shimla               350   km     4.5        85           0.5755    
...
```

## File Structure

```
Weekend_Getaway_Ranker/
├── ranker.py                    # Main ranking script
├── generate_sample_outputs.py   # Script to generate sample outputs
├── dataset.csv                  # Travel dataset
├── requirements.txt             # Python dependencies
├── README.md                    # This file
└── sample_output_*.csv/txt      # Sample output files
```

## Customization

You can customize the ranking weights by modifying the `calculate_score()` function in `ranker.py`:

```python
def calculate_score(row, distance_weight=0.35, rating_weight=0.35, popularity_weight=0.30):
    # Adjust weights as needed (should sum to 1.0)
```

## License

This project is created for educational purposes.
