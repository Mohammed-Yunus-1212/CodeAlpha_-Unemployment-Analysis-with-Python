import pandas as pd
import numpy as np
import os

# Accurate Coordinates for Indian States & Union Territories (Lat, Lon)
INDIA_STATE_COORDS = {
    'Andhra Pradesh': (15.9129, 79.7400),
    'Assam': (26.2006, 92.9376),
    'Bihar': (25.0961, 85.3131),
    'Chandigarh': (30.7333, 76.7794),
    'Chhattisgarh': (21.2787, 81.8661),
    'Delhi': (28.7041, 77.1025),
    'Goa': (15.2993, 74.1240),
    'Gujarat': (22.2587, 71.1924),
    'Haryana': (29.0588, 76.0856),
    'Himachal Pradesh': (31.1048, 77.1734),
    'Jammu & Kashmir': (33.7782, 76.5762),
    'Jharkhand': (23.6102, 85.2799),
    'Karnataka': (15.3173, 75.7139),
    'Kerala': (10.8505, 76.2711),
    'Madhya Pradesh': (22.9734, 78.6569),
    'Maharashtra': (19.7515, 75.7139),
    'Meghalaya': (25.4670, 91.3662),
    'Odisha': (20.9517, 85.0985),
    'Puducherry': (11.9416, 79.8083),
    'Punjab': (31.1471, 75.3412),
    'Rajasthan': (27.0238, 74.2179),
    'Sikkim': (27.5330, 88.5122),
    'Tamil Nadu': (11.1271, 78.6569),
    'Telangana': (18.1124, 79.0193),
    'Tripura': (23.9408, 91.9882),
    'Uttar Pradesh': (26.8467, 80.9462),
    'Uttarakhand': (30.0668, 79.0193),
    'West Bengal': (22.9868, 87.8550)
}

def load_and_clean_data(workspace_path="."):
    file1 = os.path.join(workspace_path, "Unemployment in India.csv")
    file2 = os.path.join(workspace_path, "Unemployment_Rate_upto_11_2020.csv")

    df1 = pd.read_csv(file1)
    df2 = pd.read_csv(file2)

    # Clean column headers
    df1.columns = df1.columns.str.strip()
    df2.columns = df2.columns.str.strip()

    # Rename df1 columns
    rename_dict1 = {
        'Region': 'State',
        'Date': 'Date',
        'Frequency': 'Frequency',
        'Estimated Unemployment Rate (%)': 'Unemployment_Rate',
        'Estimated Employed': 'Employed',
        'Estimated Labour Participation Rate (%)': 'Labour_Participation_Rate',
        'Area': 'Area'
    }
    df1.rename(columns=rename_dict1, inplace=True)

    # Rename df2 columns
    cols_df2 = list(df2.columns)
    if 'Region.1' in df2.columns:
        df2.rename(columns={'Region.1': 'Zone'}, inplace=True)
    elif cols_df2.count('Region') > 1:
        idx = [i for i, c in enumerate(cols_df2) if c == 'Region']
        if len(idx) > 1:
            cols_df2[idx[1]] = 'Zone'
            df2.columns = cols_df2

    # NOTE: In raw CSV, 'longitude' header contains Latitude values (15-33°N)
    # and 'latitude' header contains Longitude values (74-92°E).
    # We fix this swap here!
    rename_dict2 = {
        'Region': 'State',
        'Date': 'Date',
        'Frequency': 'Frequency',
        'Estimated Unemployment Rate (%)': 'Unemployment_Rate',
        'Estimated Employed': 'Employed',
        'Estimated Labour Participation Rate (%)': 'Labour_Participation_Rate',
        'longitude': 'Latitude',   # Swapped header fix
        'latitude': 'Longitude'    # Swapped header fix
    }
    df2.rename(columns=rename_dict2, inplace=True)

    # Drop null rows in key columns
    df1.dropna(subset=['State', 'Date', 'Unemployment_Rate'], inplace=True)
    df2.dropna(subset=['State', 'Date', 'Unemployment_Rate'], inplace=True)

    # Strip string values
    for col in ['State', 'Area', 'Frequency']:
        if col in df1.columns:
            df1[col] = df1[col].astype(str).str.strip()
    for col in ['State', 'Zone', 'Frequency']:
        if col in df2.columns:
            df2[col] = df2[col].astype(str).str.strip()

    # Convert Date to datetime
    df1['Date'] = pd.to_datetime(df1['Date'].astype(str).str.strip(), format='%d-%m-%Y', errors='coerce')
    df2['Date'] = pd.to_datetime(df2['Date'].astype(str).str.strip(), format='%d-%m-%Y', errors='coerce')

    # Drop any failed date parses
    df1.dropna(subset=['Date'], inplace=True)
    df2.dropna(subset=['Date'], inplace=True)

    # Apply precise coordinates mapping to ensure 100% geographic accuracy
    def assign_coords(df):
        df['Latitude'] = df['State'].map(lambda s: INDIA_STATE_COORDS.get(s, (np.nan, np.nan))[0])
        df['Longitude'] = df['State'].map(lambda s: INDIA_STATE_COORDS.get(s, (np.nan, np.nan))[1])
        return df

    df1 = assign_coords(df1)
    df2 = assign_coords(df2)

    # Extract Zone metadata from df2 if available, else map by region
    state_zone_map = df2.groupby('State')['Zone'].first().to_dict()
    df1['Zone'] = df1['State'].map(lambda s: state_zone_map.get(s, 'Other'))

    # Helper function for features
    def add_features(df):
        df = df.sort_values(by=['State', 'Date']).reset_index(drop=True)
        df['Year'] = df['Date'].dt.year
        df['Month'] = df['Date'].dt.month
        df['Month_Name'] = df['Date'].dt.strftime('%b')
        df['Year_Month'] = df['Date'].dt.strftime('%Y-%m')
        
        # Covid period tag: Lockdown began March/April 2020 in India
        df['Period'] = np.where(df['Date'] < '2020-03-01', 'Pre-COVID (May 2019 - Feb 2020)', 'COVID Impact (Mar 2020 - Oct 2020)')
        
        # Estimated Unemployed people count: Employed / (1 - Rate) * Rate
        rate_decimal = df['Unemployment_Rate'] / 100.0
        rate_decimal = np.clip(rate_decimal, 0, 0.99)
        total_labour = df['Employed'] / (1.0 - rate_decimal)
        df['Estimated_Unemployed'] = total_labour * rate_decimal
        df['Estimated_Labour_Force'] = total_labour
        
        return df

    df1 = add_features(df1)
    df2 = add_features(df2)

    return df1, df2

if __name__ == "__main__":
    d1, d2 = load_and_clean_data(".")
    print("df1 shape:", d1.shape)
    print("df2 shape:", d2.shape)
    print("Sample Coordinates (Goa):", d1[d1['State']=='Goa'][['State', 'Latitude', 'Longitude']].head(1))
