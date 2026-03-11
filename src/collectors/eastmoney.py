#!/usr/bin/env python3
"""
东方财富数据收集器
获取A股市场数据、资金流向、行业板块
"""

import requests
import json
import os
from datetime import datetime

class EastMoneyCollector:
    """东方财富数据收集器"""
    
    # 东方财富API接口
    BASE_URL = "https://push2.eastmoney.com/api"
    
    def __init__(self, output_dir="data"):
        self.output_dir = output_dir
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        os.makedirs(output_dir, exist_ok=True)
        
    def fetch_market_overview(self):
        """获取市场概览"""
        try:
            # 上证指数、深证成指、创业板指
            url = f"{self.BASE_URL}/qt/stock/get"
            params = {
                'secid': '1.000001',  # 上证指数
                'fields': 'f43,f44,f45,f46,f47,f48,f57,f58,f60'
            }
            
            response = self.session.get(url, params=params, timeout=30)
            data = response.json()
            
            return {
                'source': '东方财富',
                'fetch_time': datetime.now().isoformat(),
                'market_data': data
            }
            
        except Exception as e:
            print(f"Error fetching market overview: {e}")
            return None
    
    def fetch_north_bound(self):
        """获取北向资金流向"""
        try:
            url = "https://push2.eastmoney.com/api/qt/kamt.rtmin/get"
            response = self.session.get(url, timeout=30)
            data = response.json()
            
            return {
                'source': '东方财富',
                'fetch_time': datetime.now().isoformat(),
                'north_bound': data
            }
            
        except Exception as e:
            print(f"Error fetching north bound: {e}")
            return None
    
    def fetch_sector_flow(self):
        """获取行业资金流向"""
        try:
            url = "https://push2.eastmoney.com/api/qt/clist/get"
            params = {
                'pn': 1,
                'pz': 20,
                'po': 1,
                'np': 1,
                'fltt': 2,
                'invt': 2,
                'fid': 'f20',  # 按主力净流入排序
                'fs': 'm:90+t:2',
                'fields': 'f12,f13,f14,f20,f21,f23,f24,f25,f26,f27,f28'
            }
            
            response = self.session.get(url, params=params, timeout=30)
            data = response.json()
            
            return {
                'source': '东方财富',
                'fetch_time': datetime.now().isoformat(),
                'sector_flow': data
            }
            
        except Exception as e:
            print(f"Error fetching sector flow: {e}")
            return None
    
    def save_data(self, data, filename):
        """保存数据"""
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            
        print(f"Data saved to {filepath}")
        return filepath


def main():
    """主函数"""
    collector = EastMoneyCollector()
    
    # 收集市场概览
    market_data = collector.fetch_market_overview()
    if market_data:
        collector.save_data(market_data, 'eastmoney_market.json')
    
    # 收集北向资金
    north_data = collector.fetch_north_bound()
    if north_data:
        collector.save_data(north_data, 'eastmoney_north.json')
    
    # 收集行业资金流向
    sector_data = collector.fetch_sector_flow()
    if sector_data:
        collector.save_data(sector_data, 'eastmoney_sector.json')
    
    print("东方财富数据收集完成")


if __name__ == "__main__":
    main()
