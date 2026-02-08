import unittest
from unittest.mock import patch, MagicMock
import asyncio
from tools import get_weather, search_web

class TestTools(unittest.IsolatedAsyncioTestCase):
    @patch('tools.requests.get')
    async def test_get_weather_success(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = "Sunny, 25°C"
        mock_get.return_value = mock_response

        result = await get_weather(None, "Dhaka")
        self.assertEqual(result, "Sunny, 25°C")
        mock_get.assert_called_once_with("https://wttr.in/Dhaka?format=3", timeout=10)

    @patch('tools.requests.get')
    async def test_get_weather_timeout(self, mock_get):
        import requests
        mock_get.side_effect = requests.exceptions.Timeout

        result = await get_weather(None, "Dhaka")
        self.assertIn("An error occured", result)

    @patch('tools.DuckDuckGoSearchRun')
    async def test_search_web_success(self, mock_ddg):
        mock_instance = mock_ddg.return_value
        mock_instance.run.return_value = "Search results for AI"

        result = await search_web(None, "AI news")
        self.assertEqual(result, "Search results for AI")
        mock_instance.run.assert_called_once_with(tool_input="AI news")

if __name__ == '__main__':
    unittest.main()
