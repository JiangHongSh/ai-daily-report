#!/usr/bin/env python3
"""
美股数据收集器 (Finnhub API)
获取美股科技股、中概股数据
"""

import requests
import json
import os
from datetime import datetime

class FinnhubCollector:
    """Finnhub美股数据收集器"""
    
    BASE_URL = "https://finnhub.io/api/v1"
    
    def __init__(self, api_key=None, output_dir="data"):
        self.api_key = api_key or os.getenv('FINNHUB_API_KEY')
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
    def fetch_quote(self, symbol):
        """获取股票报价"""
        try:
            url = f"{self.BASE_URL}/quote"
            params = {
                'symbol': symbol,
                'token': self.api_key
            }
            
            response = requests.get(url, params=params, timeout=30)
            data = response.json()
            
            return {
                'symbol': symbol,
                'data': data,
                'fetch_time': datetime.now().isoformat()
            }
            
        except Exception as e:
            print(f"Error fetching quote for {symbol}: {e}")
            return None
    
    def fetch_market_news(self, category='general'):
        """获取市场新闻"""
        try:
            url = f"{self.BASE_URL}/news"
            params = {
                'category': category,
                'token': self.api_key
            }
            
            response = requests.get(url, params=params, timeout=30)
            data = response.json()
            
            return {
                'category': category,
                'news': data,
                'fetch_time': datetime.now().isoformat()
            }
            
        except Exception as e:
            print(f"Error fetching market news: {e}")
            return None
    
    def fetch_tech_stocks(self):
        """获取科技股数据"""
        tech_symbols = ['NVDA', 'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'META', 'TSLA', 'AMD']
        
        results = []
        for symbol in tech_symbols:
            quote = self.fetch_quote(symbol)
            if quote:
                results.append(quote)
                
        return {
            'source': 'Finnhub',
            'fetch_time': datetime.now().isoformat(),
            'tech_stocks': results
        }
    
    def fetch_chinese_stocks(self):
        """获取中概股数据"""
        chinese_symbols = ['BABA', 'JD', 'PDD', 'NIO', 'XPEV', 'LI', 'BIDU', 'TME']
        
        results = []
        for symbol in chinese_symbols:
            quote = self.fetch_quote(symbol)
            if quote:
                results.append(quote)
                
        return {
            'source': 'Finnhub',
            'fetch_time': datetime.now().isoformat(),
            'chinese_stocks': results
        }
    
    def save_data(self, data, filename):
        """保存数据"""
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            
        print(f"Data saved to {filepath}")
        return filepath


def main():
    """主函数"""
    api_key = os.getenv('FINNHUB_API_KEY')
    
    if not api_key:
        print("Warning: FINNHUB_API_KEY not set, skipping Finnhub data collection")
        return
    
    collector = FinnhubCollector(api_key=api_key)
    
    # 收集科技股数据
    tech_data = collector.fetch_tech_stocks()
    collector.save_data(tech_data, 'finnhub_tech.json')
    
    # 收集中概股数据
    chinese_data = collector.fetch_chinese_stocks()
    collector.save_data(chinese_data, 'finnhub_chinese.json')
    
    # 收集市场新闻
    news_data = collector.fetch_market_news()
    if news_data:
        collector.save_data(news_data, 'finnhub_news.json')
    
    print("Finnhub美股数据收集完成")


if __name__ == "__main__":
    main()
