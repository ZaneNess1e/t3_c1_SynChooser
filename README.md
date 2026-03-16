# SynChooser - 离散信号演示系统

一个基于PyQt5的交互式离散信号可视化演示应用。

## 功能特性

- **阶跃信号 (Step Signal)**: 显示离散阶跃函数 u[n]
- **余弦信号 (Cosine Signal)**: 显示离散余弦波形
- **锯齿信号 (Sawtooth Signal)**: 显示锯齿波形
- **冲激信号 (Impulse Signal)**: 显示脉冲信号

## 系统要求

- Python 3.6+
- PyQt5
- Matplotlib
- NumPy

## 安装与运行

### 1. 克隆仓库
```bash
git clone https://github.com/yourusername/SynChooser.git
cd SynChooser
```

### 2. 安装依赖
```bash
pip install PyQt5 matplotlib numpy
```

### 3. 运行应用
```bash
python SynChooser.py
```

## 项目结构

```
SynChooser/
├── SynChooser.py      # 主应用程序
├── README.md          # 项目说明文档
├── .gitignore         # Git忽略配置
└── LICENSE            # 许可证
```

## 使用说明

1. 运行程序后，会打开图形界面窗口
2. 点击不同的按钮查看对应的信号波形
3. 信息框会显示当前显示的信号类型
4. 图形窗口显示信号的茎图 (Stem Plot)

## 可调参数

在源代码中，每个信号函数都包含可调参数部分，可以修改以下内容：

- **信号范围**: 调整起始和结束的n值
- **信号特性**: 振幅、频率、相位、周期等参数
- **阶跃位置**: 改变阶跃发生的位置

## 许可证

本项目采用MIT许可证，详见[LICENSE](LICENSE)文件。

## 作者

SynChooser 开发团队

## 贡献

欢迎提交问题报告和拉取请求。
