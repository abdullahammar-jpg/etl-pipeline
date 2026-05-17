import pytest
from unittest.mock import patch, MagicMock
import pandas as pd
from utils.load import load_data

@patch('utils.load.pd.DataFrame.to_csv')
@patch('utils.load.os.path.exists')
@patch('utils.load.gspread.service_account')
@patch('utils.load.os.getenv')
@patch('utils.load.create_engine')
def test_load_data_success(mock_create_engine, mock_getenv, mock_service_account, mock_exists, mock_to_csv):
    df = pd.DataFrame({'Title': ['A'], 'Price': [100]})
    
    # Mock OS path exists for google sheets config
    mock_exists.return_value = True
    
    # Mock gspread
    mock_gc = MagicMock()
    mock_sh = MagicMock()
    mock_sh.url = "http://test.com"
    mock_worksheet = MagicMock()
    
    mock_gc.open.return_value = mock_sh
    mock_sh.sheet1 = mock_worksheet
    mock_service_account.return_value = mock_gc
    
    # Mock DB URL
    mock_getenv.return_value = 'postgresql://user:pass@localhost:5432/db'
    mock_engine = MagicMock()
    mock_create_engine.return_value = mock_engine
    
    # Mock to_sql
    with patch('utils.load.pd.DataFrame.to_sql') as mock_to_sql:
        load_data(df)
        
        # Verify CSV
        mock_to_csv.assert_called_once_with('products.csv', index=False)
        
        # Verify Sheets
        mock_service_account.assert_called_once()
        mock_worksheet.update.assert_called_once()
        
        # Verify DB
        mock_create_engine.assert_called_once_with('postgresql://user:pass@localhost:5432/db')
        mock_to_sql.assert_called_once()

@patch('utils.load.pd.DataFrame.to_csv')
@patch('utils.load.os.path.exists')
@patch('utils.load.os.getenv')
def test_load_data_no_credentials(mock_getenv, mock_exists, mock_to_csv):
    df = pd.DataFrame({'Title': ['A'], 'Price': [100]})
    
    mock_exists.return_value = False
    mock_getenv.return_value = None
    
    load_data(df)
    
    mock_to_csv.assert_called_once_with('products.csv', index=False)

def test_load_data_exception():
    load_data("invalid data")
