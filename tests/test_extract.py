import pytest
from unittest.mock import patch, MagicMock
import pandas as pd
from utils.extract import scrape_main

@patch('utils.extract.requests.get')
def test_scrape_main_success(mock_get):
    mock_response = MagicMock()
    mock_response.text = '''
        <div class="collection-card">
            <h3 class="product-title">Test Product</h3>
            <div class="price-container"><span class="price">$100.00</span></div>
            <div class="product-details">
                <p style="font-size: 14px; color: #777;">Rating: ⭐ 4.5 / 5</p>
                <p style="font-size: 14px; color: #777;">2 Colors</p>
                <p style="font-size: 14px; color: #777;">Size: L</p>
                <p style="font-size: 14px; color: #777;">Gender: Men</p>
            </div>
        </div>
    '''
    
    def side_effect(url, **kwargs):
        if 'page2' in url:
            empty_mock = MagicMock()
            empty_mock.text = '<html></html>'
            return empty_mock
        return mock_response
        
    mock_get.side_effect = side_effect

    df = scrape_main()

    assert not df.empty
    assert len(df) == 1
    assert df.iloc[0]['Title'] == 'Test Product'
    assert df.iloc[0]['Price'] == '$100.00'
    assert df.iloc[0]['Rating'] == 'Rating: ⭐ 4.5 / 5'
    assert df.iloc[0]['Colors'] == '2 Colors'
    assert df.iloc[0]['Size'] == 'Size: L'
    assert df.iloc[0]['Gender'] == 'Gender: Men'
    assert 'timestamp' in df.columns

@patch('utils.extract.requests.get')
def test_scrape_main_request_exception(mock_get):
    import requests
    mock_get.side_effect = requests.exceptions.RequestException("Connection error")
    df = scrape_main()
    assert df.empty

@patch('utils.extract.requests.get')
def test_scrape_main_parsing_error(mock_get):
    mock_response = MagicMock()
    mock_response.text = '''
        <div class="collection-card">
            <h3 class="product-title">Test Product</h3>
        </div>
    '''
    
    def side_effect(url, **kwargs):
        if 'page2' in url:
            empty_mock = MagicMock()
            empty_mock.text = '<html></html>'
            return empty_mock
        return mock_response
        
    mock_get.side_effect = side_effect

    df = scrape_main()
    assert df.empty
