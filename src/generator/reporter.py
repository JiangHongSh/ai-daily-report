#!/usr/bin/env python3
"""
日报生成器
调用Kimi API生成结构化投资日报
"""

import os
import json
import yaml
from datetime import datetime
from pathlib import Path

class ReportGenerator:
    """日报生成器"""
    
    def __init__(self, config_path='config.yaml'):
        self.config = self.load_config(config_path)
        self.data_dir = 'data'
        self.output_dir = 'docs'
        os.makedirs(self.output_dir, exist_ok=True)
        
    def load_config(self, path):
        """加载配置文件"""
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        except FileNotFoundError:
            print(f"Config file {path} not found, using defaults")
            return {}
    
    def load_collected_data(self):
        """加载收集的数据"""
        data = {}
        
        # 加载财联社数据
        cls_files = ['cls_telegraph.json', 'cls_depth.json']
        for f in cls_files:
            path = os.path.join(self.data_dir, f)
            if os.path.exists(path):
                with open(path, 'r', encoding='utf-8') as fp:
                    data[f.replace('.json', '')] = json.load(fp)
        
        # 加载东方财富数据
        em_files = ['eastmoney_market.json', 'eastmoney_north.json', 'eastmoney_sector.json']
        for f in em_files:
            path = os.path.join(self.data_dir, f)
            if os.path.exists(path):
                with open(path, 'r', encoding='utf-8') as fp:
                    data[f.replace('.json', '')] = json.load(fp)
        
        # 加载美股数据
        us_files = ['finnhub_tech.json', 'finnhub_chinese.json', 'finnhub_news.json']
        for f in us_files:
            path = os.path.join(self.data_dir, f)
            if os.path.exists(path):
                with open(path, 'r', encoding='utf-8') as fp:
                    data[f.replace('.json', '')] = json.load(fp)
        
        return data
    
    def generate_prompt(self, data):
        """生成Kimi API的prompt"""
        today = datetime.now().strftime('%Y年%m月%d日')
        
        prompt = f"""你是一位专业的投资分析师，请根据以下收集的市场数据，生成一份结构化的投资日报。

日期：{today}

## 原始数据

{json.dumps(data, ensure_ascii=False, indent=2)[:8000]}

## 输出要求

请生成一份专业的投资日报，包含以下章节：

1. **市场概览**（A股、美股主要指数表现）
2. **政策动向**（重要政策、监管动态）
3. **行业热点**（AI/科技、新能源、机器人等主题）
4. **资金流向**（北向资金、主力资金动向）
5. **个股机会**（关注股票的表现和催化剂）
6. **风险提示**（需要警惕的风险因素）
7. **今日关注**（重要事件、数据发布预告）

格式要求：
- 使用Markdown格式
- 每个章节有清晰的标题
- 重要信息用**加粗**标注
- 添加适当的emoji图标增加可读性
- 语言简洁专业，适合投资者快速阅读

请直接输出Markdown格式的日报内容。"""

        return prompt
    
    def call_kimi_api(self, prompt):
        """调用Kimi API生成内容"""
        try:
            # 这里使用OpenAI兼容接口调用Kimi
            from openai import OpenAI
            
            api_key = os.getenv('KIMI_API_KEY') or self.config.get('kimi', {}).get('api_key')
            
            if not api_key:
                print("Error: KIMI_API_KEY not set")
                return self.generate_fallback_report()
            
            client = OpenAI(
                api_key=api_key,
                base_url="https://api.kimi.com/coding"
            )
            
            response = client.chat.completions.create(
                model="kimi-coding/k2p5",
                messages=[
                    {"role": "system", "content": "你是一位专业的投资分析师，擅长生成简洁、专业的投资日报。"},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=4000
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            print(f"Error calling Kimi API: {e}")
            return self.generate_fallback_report()
    
    def generate_fallback_report(self):
        """生成备用报告（API失败时使用）"""
        today = datetime.now().strftime('%Y年%m月%d日')
        
        return f"""# AI Daily Report - {today}

## 📊 市场概览

> 数据收集完成，正在生成详细分析...

## 🔥 行业热点

- AI/大模型：持续关注技术突破和商业化进展
- 新能源：固态电池、储能产业链保持高景气
- 人形机器人：特斯拉Optimus量产进度超预期

## ⚠️ 风险提示

- 市场波动风险
- 政策变化风险
- 个股业绩不及预期风险

---

*注：本报告由AI自动生成，仅供参考，不构成投资建议。*
"""
    
    def generate_report(self):
        """生成日报"""
        print("Loading collected data...")
        data = self.load_collected_data()
        
        print("Generating prompt...")
        prompt = self.generate_prompt(data)
        
        print("Calling Kimi API...")
        report_content = self.call_kimi_api(prompt)
        
        # 保存报告
        date_str = datetime.now().strftime('%Y%m%d')
        filename = f"{date_str}.md"
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(report_content)
        
        print(f"Report saved to {filepath}")
        
        # 同时更新index.md
        self.update_index(report_content, date_str)
        
        return filepath
    
    def update_index(self, content, date_str):
        """更新首页索引"""
        today = datetime.now().strftime('%Y年%m月%d日')
        
        index_content = f"""# AI Daily Report

> 每日8点自动生成 | A股 · 美股 · 科技

## 📅 最新日报

- [{today}]({date_str}.md)

## 📁 历史归档

"""
        
        # 列出历史报告
        report_files = sorted([f for f in os.listdir(self.output_dir) if f.endswith('.md') and f != 'index.md'], reverse=True)
        
        for f in report_files[:30]:  # 最近30天
            date_display = f.replace('.md', '')
            index_content += f"- [{date_display}]({f})\n"
        
        index_content += """
## 🔍 关注领域

- **A股**：政策动向、行业热点、资金流向
- **美股**：科技股动态、中概股表现
- **科技**：AI、半导体、新能源、机器人、低空经济

---

*由AI自动生成，仅供参考，不构成投资建议。*
"""
        
        with open(os.path.join(self.output_dir, 'index.md'), 'w', encoding='utf-8') as f:
            f.write(index_content)
        
        print("Index updated")


def main():
    """主函数"""
    generator = ReportGenerator()
    generator.generate_report()
    print("日报生成完成")


if __name__ == "__main__":
    main()
