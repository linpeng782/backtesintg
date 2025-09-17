# 量化交易回测框架

一个专业的 Python 量化交易回测系统，支持多种回测策略和性能分析。

## 📊 项目概述

本项目是一个完整的量化交易回测框架，专注于：

- ✅ 股票交易信号回测
- ✅ 滚动回测和灵活重新平衡
- ✅ 交易成本建模
- ✅ 性能分析和风险评估
- ✅ 多种数据源支持

## 🏗️ 核心功能

### 主要模块

- **基础回测**：[`backtest.py`](backtest.py) - 核心回测引擎
- **滚动回测**：[`backtest_rolling.py`](backtest_rolling.py) - 滚动窗口回测
- **灵活回测**：[`backtest_rolling_flexible.py`](backtest_rolling_flexible.py) - 自定义重新平衡频率
- **信号获取**：[`get_buy_signal.py`](get_buy_signal.py) - 交易信号生成
- **数据获取**：[`get_bar_data.py`](get_bar_data.py), [`get_vwap_data.py`](get_vwap_data.py) - 市场数据获取

### 核心特性

#### 🔄 回测引擎
- 支持多种回测模式（简单、滚动、灵活）
- 交易成本建模（手续费、印花税、滑点）
- 详细的性能分析报告
- 可配置的重新平衡频率

#### 📈 数据管理
- 支持多种数据源（股票价格、VWAP 数据）
- 自动数据清洗和验证
- 高效的数据存储和检索

#### 📊 性能分析
- 收益率分析
- 风险指标计算（夏普比率、最大回撤）
- 详细的交易统计
- 可视化报告生成

## 🛠️ 技术栈

### 核心技术
- **Python 3.8+** - 主要编程语言
- **Pandas** - 数据处理和分析
- **NumPy** - 数值计算
- **Matplotlib** - 数据可视化
- **RQDataC** - 金融数据接口（中国市场）
- **TQDM** - 进度条显示

## 🚀 快速开始

### 安装依赖

```bash
# 进入项目目录
cd backtesting

# 安装依赖（在父目录的 requirements.txt）
pip install -r ../requirements.txt
```

### 基础使用

#### 1. 简单回测
```python
from backtest import backtest, get_performance_analysis

# 运行回测
results = backtest(
    signals_df=your_signals,  # 您的交易信号
    start_date='2020-01-01',
    end_date='2023-12-31'
)

# 分析性能
performance = get_performance_analysis(results)
print(performance)
```

#### 2. 滚动回测
```python
import backtest_rolling

# 配置滚动回测参数
results = backtest_rolling.run_rolling_backtest(
    factor_name='your_factor',
    start_date='2020-01-01',
    end_date='2023-12-31',
    rebalance_freq='monthly'
)
```

#### 3. 灵活回测
```python
import backtest_rolling_flexible

# 自定义重新平衡频率
results = backtest_rolling_flexible.run_flexible_backtest(
    signals_df=your_signals,
    rebalance_dates=custom_dates,  # 自定义重新平衡日期
    initial_capital=1000000
)
```

## 📁 文件结构

```
backtesting/
├── backtest.py                     # 核心回测引擎
├── backtest_rolling.py             # 滚动窗口回测
├── backtest_rolling_flexible.py    # 灵活重新平衡回测
├── feval_backtest.py               # 评估回测
├── feval_rolling_backtest.py       # 评估滚动回测
├── feval_rolling_backtest_csv.py   # CSV 格式评估回测
├── get_buy_signal.py               # 交易信号生成
├── get_bar_data.py                 # 股票行情数据获取
├── get_vwap_data.py                # VWAP 数据获取
└── README.md                       # 项目文档
```

## 🔧 配置说明

### 回测参数配置

```python
# 基础配置
config = {
    'initial_capital': 1000000,      # 初始资金
    'commission_rate': 0.0003,       # 手续费率
    'stamp_tax': 0.001,              # 印花税
    'slippage': 0.001,               # 滑点
    'max_holding_period': 30,        # 最大持仓天数
    'rebalance_freq': 'monthly'      # 重新平衡频率
}
```

### 数据源配置

```python
# RQDataC 配置（需要有效的账户）
import rqdatac
rqdatac.init(username='your_username', password='your_password')
```

## 📊 性能指标

回测结果包含以下主要指标：

- **收益指标**：总收益率、年化收益率、基准超额收益
- **风险指标**：波动率、最大回撤、VaR
- **风险调整收益**：夏普比率、索提诺比率、信息比率
- **交易统计**：交易次数、胜率、平均持仓期

## 🤝 贡献指南

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m '添加某个很棒的功能'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建 Pull Request

## ⚠️ 风险提示

本软件仅供教育和研究目的使用，不构成投资建议。量化交易涉及重大风险，可能不适合所有投资者。过往表现不保证未来结果。

## 📞 支持

如有问题或需要支持，请：
- 在 GitHub 上创建 Issue
- 查看代码中的注释和文档
- 参考示例和测试文件

---

**专为量化交易社区打造 ❤️**