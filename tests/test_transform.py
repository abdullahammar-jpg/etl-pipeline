import pandas as pd
from utils.transform import transform_data

def test_transform_data_success():
    data = {
        'Title': ['T-shirt 1', 'Unknown Product'],
        'Price': ['$100.00', 'Price Unavailable'],
        'Rating': ['Rating: ⭐ 4.5 / 5', 'Rating: Not Rated'],
        'Colors': ['3 Colors', '5 Colors'],
        'Size': ['Size: L', 'Size: M'],
        'Gender': ['Gender: Men', 'Gender: Women'],
        'timestamp': ['2026-05-17', '2026-05-17']
    }
    df = pd.DataFrame(data)
    
    transformed_df = transform_data(df)
    
    assert len(transformed_df) == 1
    assert transformed_df.iloc[0]['Title'] == 'T-shirt 1'
    assert transformed_df.iloc[0]['Price'] == 1600000
    assert transformed_df.iloc[0]['Rating'] == 4.5
    assert transformed_df.iloc[0]['Colors'] == 3
    assert transformed_df.iloc[0]['Size'] == 'L'
    assert transformed_df.iloc[0]['Gender'] == 'Men'

def test_transform_data_invalid_rating():
    data = {
        'Title': ['T-shirt 1'],
        'Price': ['$100.00'],
        'Rating': ['Rating: ⭐ Invalid Rating / 5'],
        'Colors': ['3 Colors'],
        'Size': ['Size: L'],
        'Gender': ['Gender: Men'],
        'timestamp': ['2026-05-17']
    }
    df = pd.DataFrame(data)
    
    transformed_df = transform_data(df)
    assert transformed_df.empty

def test_transform_data_exception():
    # Pass a list instead of dataframe to trigger exception
    df = transform_data(["invalid", "data"])
    # Exception caught and original data returned
    assert df == ["invalid", "data"]
