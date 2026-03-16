import sys
import numpy as np
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QTextEdit, QVBoxLayout, QHBoxLayout
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class SignalWindow(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("离散信号演示系统")
        self.resize(800, 600)

        # ================= 信息显示框 =================
        self.text = QTextEdit()
        self.text.setReadOnly(True)

        # ================= 图形显示框 =================
        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)

        # ================= 按钮 =================
        self.btn_step = QPushButton("阶跃信号")
        self.btn_cos = QPushButton("余弦信号")
        self.btn_saw = QPushButton("锯齿信号")
        self.btn_impulse = QPushButton("冲激信号")

        # ================= 按钮布局 =================
        button_layout = QHBoxLayout()
        button_layout.addWidget(self.btn_step)
        button_layout.addWidget(self.btn_cos)
        button_layout.addWidget(self.btn_saw)
        button_layout.addWidget(self.btn_impulse)

        # ================= 主布局 =================
        layout = QVBoxLayout()
        layout.addLayout(button_layout)
        layout.addWidget(self.canvas)
        layout.addWidget(self.text)

        self.setLayout(layout)

        # ================= 绑定按钮 =================
        self.btn_step.clicked.connect(self.show_step)
        self.btn_cos.clicked.connect(self.show_cos)
        self.btn_saw.clicked.connect(self.show_saw)
        self.btn_impulse.clicked.connect(self.show_impulse)

    # ================= 通用绘图函数 =================
    def plot_signal(self, x, y, title):

        self.figure.clear()

        ax = self.figure.add_subplot(111)

        ax.stem(x, y)

        ax.set_title(title)
        ax.set_xlabel("n")
        ax.set_ylabel("Amplitude")

        self.canvas.draw()

        self.text.append(f"当前显示: {title}")


    # ================= 阶跃信号 =================
    def show_step(self):

        # ===== 可调参数 =====

        START = -10       # 信号起始n值
        END = 10          # 信号结束n值
        STEP_POSITION = 0 # 阶跃位置 (n>=该值时信号为1)

        # ===== 生成信号 =====

        n = np.arange(START, END + 1)

        x = np.where(n >= STEP_POSITION, 1, 0)

        self.plot_signal(n, x, "离散阶跃信号 u[n]")


    # ================= 余弦信号 =================
    def show_cos(self):

        # ===== 可调参数 =====

        START = 0         # n起点
        END = 40          # n终点
        AMPLITUDE = 1     # 振幅A
        FREQUENCY = 0.2   # 角频率系数 (cos(0.2πn))
        PHASE = 0         # 相位 φ

        # ===== 生成信号 =====

        n = np.arange(START, END)

        x = AMPLITUDE * np.cos(FREQUENCY * np.pi * n + PHASE)

        self.plot_signal(n, x, "离散余弦信号 cos(ωn)")


    # ================= 锯齿信号 =================
    def show_saw(self):

        # ===== 可调参数 =====

        START = 0          # n起点
        END = 40           # n终点
        PERIOD = 10        # 锯齿周期
        AMPLITUDE = 1      # 振幅

        # ===== 生成信号 =====

        n = np.arange(START, END)

        x = AMPLITUDE * (n % PERIOD) / PERIOD

        self.plot_signal(n, x, "离散锯齿信号")


    # ================= 冲激信号 =================
    def show_impulse(self):

        # ===== 可调参数 =====

        START = -10         # n起点
        END = 10            # n终点
        IMPULSE_POSITION = 0 # 冲激位置 δ[n-k] 中的k
        AMPLITUDE = 1       # 冲激幅度

        # ===== 生成信号 =====

        n = np.arange(START, END + 1)

        x = np.zeros(len(n))

        x[n == IMPULSE_POSITION] = AMPLITUDE

        self.plot_signal(n, x, "离散冲激信号 δ[n]")


# ================= 主程序 =================

if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = SignalWindow()

    window.show()

    sys.exit(app.exec_())