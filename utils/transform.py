import pandas as pd

def transform_data(df):
    
    try:
        df = df.copy()
        

        df.dropna(inplace=True)
        df.drop_duplicates(inplace=True)
        

        df = df[~df['Title'].str.contains('Unknown Product', case=False, na=False)]
        df = df[df['Price'] != 'Price Unavailable']
        df = df[df['Rating'] != 'Rating: Not Rated']
        df = df[df['Rating'] != 'Rating: ⭐ Invalid Rating / 5']
        

        df['Price'] = df['Price'].str.replace('$', '', regex=False).str.replace(',', '', regex=False).astype('float64')
        df['Price'] = (df['Price'] * 16000).astype('float64')
        

        df['Rating'] = df['Rating'].str.extract(r'(\d+\.\d+)', expand=False).astype(float)
        

        df['Colors'] = df['Colors'].str.extract(r'(\d+)', expand=False).astype(int)
        

        df['Size'] = df['Size'].str.replace('Size: ', '', regex=False).str.strip()
        

        df['Gender'] = df['Gender'].str.replace('Gender: ', '', regex=False).str.strip()
        

        df.dropna(inplace=True)
        
        return df
    except Exception as e:
        print(f"Error during transformation: {e}")
        return df
