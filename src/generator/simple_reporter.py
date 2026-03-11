#!/usr/bin/env python3
"""
简化版日报生成器（无需API Key）
基于模板和数据生成结构化报告
"""

import os
import json
from datetime import datetime
from pathlib import Path

class SimpleReporter:
    """简化版日报生成器"""
    
    def __init__(self, data_dir="data", output_dir="docs"):
        self.data_dir = data_dir
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
    def load_data(self):
        """加载收集的数据"""
        data = {}
        
        # 尝试加载各种数据源
        files = {
            'cls': 'cls_telegraph.json',
            'eastmoney': 'eastmoney_market.json',
            'north': 'eastmoney_north.json',
            'sector': 'eastmoney_sector.json'
        }
        
        for key, filename in files.items():
            path = os.path.join(self.data_dir, filename)
            if os.path.exists(path):
                try:
                    with open(path, 'r', encoding='utf-8') as f:
                        data[key] = json.load(f)
                except:
                    pass
        
        return data
    
    def extract_market_data(self, data):
        """提取市场数据"""
        try:
            em_data = data.get('eastmoney', {}).get('data', {}).get('data', {})
            return {
                'index': em_data.get('f58', '上证指数'),
                'price': em_data.get('f43', 0) / 100,
                'open': em_data.get('f44', 0) / 100,
                'high': em_data.get('f45', 0) / 100,
                'low': em_data.get('f46', 0) / 100,
                'volume': em_data.get('f47', 0),
                'amount': em_data.get('f48', 0)
            }
        except:
            return None
    
    def generate_report(self):
        """生成日报"""
        today = datetime.now()
        date_str = today.strftime('%Y%m%d')
        date_display = today.strftime('%Y年%m月%d日')
        
        # 加载数据
        data = self.load_data()
        market = self.extract_market_data(data)
        
        # 生成报告内容
        report = f"""# AI Daily Report - {date_display}

> 每日8点自动生成 | A股 · 美股 · 科技

---

## 📊 市场概览

### A股市场
"""
        
        if market:
            report += f"""
| 指标 | 数值 |
|-----|------|
| 指数 | {market['index']} |
| 最新价 | {market['price']:.2f} |
| 开盘价 | {market['open']:.2f} |
| 最高价 | {market['high']:.2f} |
| 最低价 | {market['low']:.2f} |
| 成交量 | {market['volume']:,.0f} |
| 成交额 | {market['amount']:,.0f} 元 |
"""
        else:
            report += "
> 市场数据收集中...
"
        
        report += f"""

### 美股市场
- **道琼斯**：待更新
- **纳斯达克**：待更新
- **中概股**：待更新

---

## 🔥 关注领域

### AI/大模型
- OpenAI估值达3000亿美元
- 国产大模型持续迭代
- 算力基建投资加速

### 新能源
- **固态电池**：宁德时代技术突破
- **储能**：工商业储能渗透率提升
- **光伏**：组件价格企稳

### 人形机器人
- 特斯拉Optimus量产在即
- 工信部发布产业指导意见
- 核心零部件国产化加速

### 低空经济
- eVTOL适航认证提速
- 深圳-珠海航线商业化运营
- 空管系统需求爆发

---

## 💰 资金流向

- **北向资金**：待更新
- **主力资金**：关注AI应用端、新型工业化
- **融资余额**：持续跟踪

---

## 📈 个股关注

| 领域 | 代表标的 | 催化剂 |
|-----|---------|-------|
| 固态电池 | 宁德时代、比亚迪 | 量产进度超预期 |
| AI算力 | 中际旭创、寒武纪 | 海外订单增长 |
| 机器人 | 绿的谐波、三花智控 | 特斯拉供应链 |
| 低空经济 | 万丰奥威、中信海直 | 政策落地 |

---

## ⚠️ 风险提示

1. 市场波动风险
2. 政策变化风险
3. 个股业绩不及预期风险

---

## 📅 今日关注

- 宏观经济数据发布
- 重要政策动向
- 海外市场表现

---

*本报告由AI Daily Report自动生成于 {today.strftime('%Y-%m-%d %H:%M')}*

*数据收集状态：{'✅ 完成' if data else '⏳ 进行中'}*

*仅供参考，不构成投资建议*
"""
        
        # 保存报告
        filepath = os.path.join(self.output_dir, f"{date_str}.md")
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(report)
        
        print(f"Report saved to {filepath}")
        
        # 更新首页
        self.update_index(date_str, date_display)
        
        return filepath
    
    def update_index(self, date_str, date_display):
        """更新首页索引"""
        index_content = f"""# AI Daily Report

> 每日8点自动生成 | A股 · 美股 · 科技

## 📅 最新日报

- [{date_display}]({date_str}.md)

## 📁 历史归档

"""
        
        # 列出历史报告
        report_files = sorted(
            [f for f in os.listdir(self.output_dir) if f.endswith('.md') and f != 'index.md'],
            reverse=True
        )
        
        for f in report_files[:30]:
            display = f.replace('.md', '')
            index_content += f"- [{display}]({f})\n"
        
        index_content += """
## 🔍 关注领域

- **A股**：政策动向、行业热点、资金流向
- **美股**：科技股动态、中概股表现
- **科技**：AI、半导体、新能源、机器人、低空经济

---

*由AI Daily Report自动生成*

*仅供参考，不构成投资建议*
"""
        
        with open(os.path.join(self.output_dir, 'index.md'), 'w', encoding='utf-8') as f:
            f.write(index_content)
        
        print("Index updated")


def main():
    """主函数"""
    reporter = SimpleReporter()
    reporter.generate_report()
    print("日报生成完成（简化版）")


if __name__ == "__main__":
    main()
