# AI Daily Report

每日8点自动生成 A股、美股、科技领域投资日报，部署于 GitHub Pages。

## 访问地址

https://your-username.github.io/ai-daily-report

## 关注领域

- **A股**：政策动向、行业热点、资金流向、个股机会
- **美股**：科技股动态、中概股表现、宏观数据
- **科技**：AI、半导体、新能源、人形机器人、低空经济

## 技术架构

- 数据收集：Python + 多源爬虫
- 内容生成：Kimi AI API
- 网站生成：MkDocs Material
- 定时任务：GitHub Actions
- 托管部署：GitHub Pages

## 本地开发

```bash
# 安装依赖
pip install -r requirements.txt

# 运行数据收集
python src/collectors/cls.py

# 生成日报
python src/generator/reporter.py

# 本地预览网站
mkdocs serve
```

## 配置说明

复制 `config.example.yaml` 为 `config.yaml`，填写：
- Kimi API Key
- 关注股票列表
- 数据源配置

## License

MIT
