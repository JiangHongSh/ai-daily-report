#!/usr/bin/env python3
"""
财联社数据收集器
抓取A股最新新闻、政策、行业热点
"""

import requests
import json
import os
from datetime import datetime
from bs4 import BeautifulSoup

class CLSCollector:
    """财联社数据收集器"""
    
    BASE_URL = "https://www.cls.cn/"
    TELEGRAPH_URL = "https://www.cls.cn/telegraph"
    
    def __init__(self, output_dir="data"):
        self.output_dir = output_dir
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        os.makedirs(output_dir, exist_ok=True)
        
    def fetch_telegraph(self):
        """获取财联社电报（实时快讯）"""
        try:
            response = self.session.get(self.TELEGRAPH_URL, timeout=30)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 提取新闻列表（根据实际页面结构调整选择器）
            news_items = []
            # 这里需要根据实际页面结构解析
            
            return {
                'source': '财联社电报',
                'fetch_time': datetime.now().isoformat(),
                'items': news_items
            }
            
        except Exception as e:
            print(f"Error fetching CLS telegraph: {e}")
            return None
    
    def fetch_depth(self):
        """获取财联社深度报道"""
        try:
            # 深度报道页面
            url = f"{self.BASE_URL}depth"
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            
            return {
                'source': '财联社深度',
                'fetch_time': datetime.now().isoformat(),
                'content': response.text[:5000]  # 临时存储原始内容
            }
            
        except Exception as e:
            print(f"Error fetching CLS depth: {e}")
            return None
    
    def save_data(self, data, filename=None):
        """保存数据到文件"""
        if filename is None:
            date_str = datetime.now().strftime('%Y%m%d')
            filename = f"cls_{date_str}.json"
            
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            
        print(f"Data saved to {filepath}")
        return filepath


def main():
    """主函数"""
    collector = CLSCollector()
    
    # 收集电报快讯
    telegraph_data = collector.fetch_telegraph()
    if telegraph_data:
        collector.save_data(telegraph_data, 'cls_telegraph.json')
    
    # 收集深度报道
    depth_data = collector.fetch_depth()
    if depth_data:
        collector.save_data(depth_data, 'cls_depth.json')
    
    print("财联社数据收集完成")


if __name__ == "__main__":
    main()
