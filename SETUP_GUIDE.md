# AI Daily Report - 剩余配置步骤

## 一、配置GitHub Pages（必须）

1. 访问 https://github.com/JiangHongSh/ai-daily-report/settings/pages
2. 在 **Build and deployment** 部分：
   - Source 选择 **GitHub Actions**
3. 点击 **Save**

---

## 二、配置Kimi API Key（必须）

1. 访问 https://github.com/JiangHongSh/ai-daily-report/settings/secrets/actions
2. 点击 **New repository secret**
3. 填写：
   - **Name**: `KIMI_API_KEY`
   - **Value**: 你的Kimi API密钥（从 https://www.kimi.com 获取）
4. 点击 **Add secret**

---

## 三、配置Finnhub API Key（可选，用于美股数据）

1. 访问 https://finnhub.io/ 注册免费账号
2. 获取API Key
3. 在GitHub Secrets中添加：
   - **Name**: `FINNHUB_API_KEY`
   - **Value**: 你的Finnhub API Key

---

## 四、手动触发测试（推荐）

1. 访问 https://github.com/JiangHongSh/ai-daily-report/actions
2. 点击 **Daily Report Generator**
3. 点击 **Run workflow** → 选择分支 **main** → 点击 **Run workflow**
4. 等待运行完成（约2-3分钟）

---

## 五、访问网站

部署完成后访问：
- **网站地址**: https://jianghongsh.github.io/ai-daily-report

---

## 六、自定义配置（可选）

1. 复制 `config.example.yaml` 为 `config.yaml`
2. 修改以下内容：
   ```yaml
   watchlist:
     A股:
       - 代码: "你的股票代码"
         名称: "股票名称"
   
   tech_themes:
     - 你关注的科技主题
   ```
3. 提交修改到GitHub

---

## 配置完成检查清单

- [ ] GitHub Pages已开启
- [ ] KIMI_API_KEY已添加
- [ ] 手动测试运行成功
- [ ] 网站可以正常访问

---

**需要帮助？**
- Kimi API Key获取：https://www.kimi.com → 设置 → API密钥
- GitHub Pages文档：https://docs.github.com/pages
