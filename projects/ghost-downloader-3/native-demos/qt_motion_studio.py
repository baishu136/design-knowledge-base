#!/usr/bin/env python3
"""Ghost Downloader 3 原生 PyQt6 交互动效工作台（独立重写研究）。

用途：补齐 HTML 浏览器无法真实呈现的桌面无边框顶层浮窗通知栈、系统不抢焦弹出队列与
Qt QPainter / QPropertyAnimation / QVariantAnimation 原生渲染曲线。

许可与边界：本文件为独立重写演示（original-reimplementation），参数对应
XiaoYouChR/Ghost-Downloader-3 @ 17b7576163af（GPL-3.0）。不含业务下载引擎或
pyside6-fluent-widgets 外部依赖。

运行示例：
  python projects/ghost-downloader-3/native-demos/qt_motion_studio.py
  python projects/ghost-downloader-3/native-demos/qt_motion_studio.py --tab popup-slide-stack
  QT_QPA_PLATFORM=offscreen python projects/ghost-downloader-3/native-demos/qt_motion_studio.py --self-test
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass

from PyQt6.QtCore import (
    QEasingCurve,
    QPoint,
    QPointF,
    QPropertyAnimation,
    QRect,
    QRectF,
    Qt,
    QTimer,
    QVariantAnimation,
    pyqtSignal,
)
from PyQt6.QtGui import QColor, QFont, QFontMetrics, QPainter, QPainterPath, QPen
from PyQt6.QtWidgets import (
    QApplication,
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)


def make_bezier_curve(x1: float, y1: float, x2: float, y2: float) -> QEasingCurve:
    """构造与 Ghost Downloader 3 一致的单段三次贝塞尔缓动曲线。"""
    curve = QEasingCurve(QEasingCurve.Type.BezierSpline)
    curve.addCubicBezierSegment(QPointF(x1, y1), QPointF(x2, y2), QPointF(1.0, 1.0))
    return curve


# ---------------------------------------------------------------------------
# 1. PopupStack 真桌面无边框通知栈（333 / 167 / 250 ms + 右滑 > width/3）
# ---------------------------------------------------------------------------
class NativeAcrylicPopup(QWidget):
    """桌面无边框不抢焦亚克力风格浮窗，支持向右拖拽超 1/3 宽度关闭。"""

    WIDTH = 364
    dismissed = pyqtSignal(object, str)

    def __init__(self, seq: int, persistent: bool, parent: QWidget | None = None):
        super().__init__(parent)
        self.seq = seq
        self.persistent = persistent
        self.exiting = False
        self._drag_origin: QPoint | None = None
        self._base_pos = QPoint()
        self._anim: QPropertyAnimation | None = None

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
            | Qt.WindowType.WindowDoesNotAcceptFocus
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating, True)
        self.setFixedWidth(self.WIDTH)

        root = QVBoxLayout(self)
        root.setContentsMargins(16, 12, 14, 14)
        root.setSpacing(4)

        head = QHBoxLayout()
        tag = QLabel(f"Ghost Downloader · {'长驻任务' if persistent else '通知'} #{seq}")
        tag.setStyleSheet("color:#9ca8bc;font-size:11px;font-weight:600;background:transparent;")
        close_btn = QPushButton("×")
        close_btn.setFixedSize(22, 22)
        close_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        close_btn.setStyleSheet(
            "QPushButton{border:0;border-radius:6px;background:transparent;color:#cbd5e1;font-size:15px;}"
            "QPushButton:hover{background:#ffffff1f;color:#ffffff;}"
        )
        close_btn.clicked.connect(lambda: self.dismissed.emit(self, "点击关闭"))
        head.addWidget(tag)
        head.addStretch(1)
        head.addWidget(close_btn)
        root.addLayout(head)

        title = QLabel("Linux-Kernel-6.12.tar.xz · 62%" if persistent else "下载任务已完成")
        title.setStyleSheet("color:#f8fafc;font-size:13px;font-weight:700;background:transparent;")
        desc = QLabel(
            "34.8 MB/s · 沉底优先保留，向右拖拽超过 1/3 宽度关闭"
            if persistent
            else f"Release-{seq}.zip 已保存 · 333 ms 滑入 / 167 ms 滑出"
        )
        desc.setStyleSheet("color:#cbd5e1;font-size:12px;background:transparent;")
        root.addWidget(title)
        root.addWidget(desc)

        if persistent:
            bar = QFrame()
            bar.setFixedHeight(3)
            bar.setStyleSheet("background:#38bdf8;border-radius:1px;")
            root.addSpacing(4)
            root.addWidget(bar)

        self.adjustSize()

    def paintEvent(self, event):  # noqa: N802
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        rect = QRectF(self.rect()).adjusted(1, 1, -1, -1)
        p.setBrush(QColor(22, 26, 36, 232))
        p.setPen(QPen(QColor(255, 255, 255, 42), 1.0))
        p.drawRoundedRect(rect, 9.0, 9.0)

    def animate_to(self, target: QPoint, duration: int, curve: QEasingCurve, on_done=None):
        if self._anim is not None:
            self._anim.stop()
        anim = QPropertyAnimation(self, b"pos", self)
        anim.setDuration(duration)
        anim.setStartValue(self.pos())
        anim.setEndValue(target)
        anim.setEasingCurve(curve)
        if on_done is not None:
            anim.finished.connect(on_done)
        self._anim = anim
        anim.start()

    def mousePressEvent(self, event):  # noqa: N802
        if event.button() == Qt.MouseButton.LeftButton and not self.exiting:
            self._drag_origin = event.globalPosition().toPoint()
            self._base_pos = self.pos()
            if self._anim is not None:
                self._anim.stop()

    def mouseMoveEvent(self, event):  # noqa: N802
        if self._drag_origin is not None and not self.exiting:
            dx = max(0, event.globalPosition().toPoint().x() - self._drag_origin.x())
            self.move(self._base_pos.x() + dx, self._base_pos.y())

    def mouseReleaseEvent(self, event):  # noqa: N802
        if self._drag_origin is None or self.exiting:
            return
        dx = max(0, event.globalPosition().toPoint().x() - self._drag_origin.x())
        self._drag_origin = None
        if dx > self.WIDTH / 3:
            self.dismissed.emit(self, "右滑超 1/3 宽度关闭")
        else:
            self.animate_to(self._base_pos, 250, make_bezier_curve(0.55, 0.55, 0.0, 1.0))


class PopupStackController:
    """复现 desktop_notification.py 的 333 / 167 / 250 ms 桌面通知队列。"""

    SCREEN_MARGIN = 12
    SPACING = 8
    ENTER_MS = 333
    EXIT_MS = 167
    MOVE_MS = 250

    def __init__(self, on_status):
        self.items: list[NativeAcrylicPopup] = []
        self.seq = 0
        self.on_status = on_status

    def _screen_rect(self) -> QRect:
        screen = QApplication.primaryScreen()
        return screen.availableGeometry() if screen else QRect(0, 0, 1280, 720)

    def _ordered(self) -> list[NativeAcrylicPopup]:
        # 长驻任务沉底，短时通知叠在上方
        return [i for i in self.items if i.persistent] + [i for i in self.items if not i.persistent]

    def rearrange(self, skip: NativeAcrylicPopup | None = None):
        geo = self._screen_rect()
        bottom = geo.bottom() - self.SCREEN_MARGIN
        right_x = geo.right() - self.SCREEN_MARGIN - NativeAcrylicPopup.WIDTH
        curve = make_bezier_curve(0.55, 0.55, 0.0, 1.0)
        for item in self._ordered():
            target = QPoint(right_x, bottom - item.height())
            bottom -= item.height() + self.SPACING
            if item is not skip and not item.exiting:
                item.animate_to(target, self.MOVE_MS, curve)

    def push(self, persistent: bool) -> NativeAcrylicPopup:
        if len(self.items) >= 3:
            victim = next((i for i in self.items if not i.persistent), self.items[0])
            self.dismiss(victim, "超过上限淘汰旧项")
        self.seq += 1
        pop = NativeAcrylicPopup(self.seq, persistent)
        pop.dismissed.connect(self.dismiss)
        self.items.append(pop)

        geo = self._screen_rect()
        right_x = geo.right() - self.SCREEN_MARGIN - NativeAcrylicPopup.WIDTH
        # 先计算目标纵坐标
        ordered = self._ordered()
        y = geo.bottom() - self.SCREEN_MARGIN
        target_y = y - pop.height()
        for item in ordered:
            if item is pop:
                target_y = y - item.height()
                break
            y -= item.height() + self.SPACING

        pop.move(geo.right() + 24, target_y)
        pop.show()
        self.rearrange(skip=pop)
        pop.animate_to(QPoint(right_x, target_y), self.ENTER_MS, make_bezier_curve(0.0, 0.0, 0.0, 1.0))
        self.on_status(f"已推送桌面原生浮窗 #{self.seq}（333 ms 滑入 · 当前堆叠 {len(self.items)} 个）")
        return pop

    def dismiss(self, pop: NativeAcrylicPopup, reason: str):
        if pop.exiting or pop not in self.items:
            return
        pop.exiting = True
        self.items.remove(pop)
        geo = self._screen_rect()
        target = QPoint(geo.right() + 28, pop.y())
        pop.animate_to(target, self.EXIT_MS, make_bezier_curve(1.0, 0.0, 1.0, 1.0), on_done=pop.close)
        self.rearrange()
        self.on_status(f"{reason} · 167 ms 滑出，其余 250 ms 重排（剩余 {len(self.items)} 个）")

    def dismiss_all(self):
        for pop in list(self.items):
            pop.close()
        self.items.clear()


# ---------------------------------------------------------------------------
# 2. SegmentedProgressBar（16 ms QTimer + FILL_EASING=0.25 + 相邻融合）
# ---------------------------------------------------------------------------
@dataclass
class Segment:
    start: float
    end: float
    pos: float
    shown: float


class SegmentedProgressWidget(QWidget):
    FILL_EASING = 0.25
    TOTAL = 1000.0

    def __init__(self, on_status):
        super().__init__()
        self.on_status = on_status
        self.mode = "run"
        self.segments = [
            Segment(0, 250, 80, 80),
            Segment(250, 500, 310, 310),
            Segment(500, 750, 560, 560),
            Segment(750, 1000, 820, 820),
        ]
        self.setMinimumHeight(26)
        self.timer = QTimer(self)
        self.timer.setInterval(16)
        self.timer.timeout.connect(self._tick)

    def merged_spans(self) -> list[tuple[float, float]]:
        raw = sorted((s.start, s.shown) for s in self.segments if s.shown > s.start)
        out: list[tuple[float, float]] = []
        for a, b in raw:
            if out and a <= out[-1][1] + 1.0:
                out[-1] = (out[-1][0], max(out[-1][1], b))
            else:
                out.append((a, b))
        return out

    def step_sample(self):
        for s in self.segments:
            s.pos = min(s.end, s.pos + 58.0)
        if not self.timer.isActive():
            self.timer.start()
        self._tick()
        self.on_status(f"推进采样 · 活跃分块 {len(self.segments)} · 融合段 {len(self.merged_spans())}")

    def split_thread(self):
        for s in self.segments:
            if s.end - s.pos > 60:
                mid = round((s.pos + s.end) / 2)
                self.segments.append(Segment(mid, s.end, mid + 36, mid))
                s.end = mid
                if not self.timer.isActive():
                    self.timer.start()
                self._tick()
                self.on_status(f"窃取拆分新线程 [{mid}, {int(self.segments[-1].end)}] · 从起点 0.25 指数生长")
                return
        self.on_status("所有分块剩余空间不足，无法继续拆分")

    def set_mode(self, mode: str):
        self.mode = mode
        self.update()
        self.on_status(f"进度条语义色已切至 {mode}")

    def _tick(self):
        active = False
        for s in self.segments:
            diff = s.pos - s.shown
            if diff > 0.8:
                s.shown += diff * self.FILL_EASING
                active = True
            else:
                s.shown = s.pos
        if not active:
            self.timer.stop()
        self.update()

    def paintEvent(self, event):  # noqa: N802
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        track = QRectF(0, (self.height() - 8) / 2, self.width(), 8)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QColor("#2b2f3a"))
        p.drawRoundedRect(track, 4, 4)

        color = {"run": QColor("#38bdf8"), "pause": QColor("#d97706"), "err": QColor("#ef4444")}[self.mode]
        p.setBrush(color)
        for a, b in self.merged_spans():
            x = a / self.TOTAL * self.width()
            w = max(4.0, (b - a) / self.TOTAL * self.width())
            p.drawRoundedRect(QRectF(x, track.y() + 1, w, 6), 3, 3)


# ---------------------------------------------------------------------------
# 3. InstallButton（2000 ms QVariantAnimation 双相伸缩旋转环 + 6 px 停止块）
# ---------------------------------------------------------------------------
class NativeInstallButton(QPushButton):
    RING_SIZE = 16
    STOP_SIZE = 6

    def __init__(self, on_status):
        super().__init__("一键安装 FFmpeg")
        self.on_status = on_status
        self.phase = "idle"
        self.progress = 68
        self.t_val = 0.0
        self.setMinimumSize(148, 40)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        self.spin_anim = QVariantAnimation(self)
        self.spin_anim.setDuration(2000)
        self.spin_anim.setStartValue(0.0)
        self.spin_anim.setEndValue(2.0)
        self.spin_anim.setLoopCount(-1)
        self.spin_anim.valueChanged.connect(self._on_spin)
        self.clicked.connect(self.cycle)

    def _on_spin(self, val):
        self.t_val = float(val)
        self.update()

    def cycle(self):
        if self.phase == "idle":
            self.phase = "spin"
            self.setText("")
            self.spin_anim.start()
            self.on_status("安装按钮：2000 ms 双相伸缩旋转环（450*t / 180*t）")
        elif self.phase == "spin":
            self.phase = "det"
            self.spin_anim.stop()
            self.update()
            self.on_status(f"安装按钮：确定进度态 {self.progress}%（顺时针扇弧 + 6 px 停止块）")
        else:
            self.phase = "idle"
            self.spin_anim.stop()
            self.setText("一键安装 FFmpeg")
            self.update()
            self.on_status("安装按钮：已复原空闲态")

    def paintEvent(self, event):  # noqa: N802
        super().paintEvent(event)
        if self.phase == "idle":
            return
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        cx, cy = self.width() / 2.0, self.height() / 2.0
        r = self.RING_SIZE / 2.0
        arc_rect = QRectF(cx - r, cy - r, self.RING_SIZE, self.RING_SIZE)

        p.setPen(QPen(QColor(255, 255, 255, 80), 2.0))
        p.drawEllipse(arc_rect)

        if self.phase == "spin":
            t = self.t_val
            start_deg, span_deg = (450 * t, 180 * t) if t <= 1.0 else (450 + 630 * (t - 1.0), 180 * (2.0 - t))
        else:
            start_deg, span_deg = 0.0, self.progress / 100.0 * 360.0

        pen = QPen(QColor("#ffffff"), 2.2)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        p.setPen(pen)
        p.drawArc(arc_rect, int((90 - start_deg) * 16), int(-span_deg * 16))

        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QColor("#ffffff"))
        p.drawRoundedRect(QRectF(cx - self.STOP_SIZE / 2, cy - self.STOP_SIZE / 2, self.STOP_SIZE, self.STOP_SIZE), 1.5, 1.5)


# ---------------------------------------------------------------------------
# 4. CollapsibleSettingGroup（200 ms OutCubic maximumHeight 折叠）
# ---------------------------------------------------------------------------
class CollapsibleSettingCard(QFrame):
    def __init__(self, title: str, rows: list[str], on_status):
        super().__init__()
        self.title = title
        self.on_status = on_status
        self.expanded = True
        self.setObjectName("SettingCard")

        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(0)

        self.hdr = QPushButton(f"▾  {title}")
        self.hdr.setCursor(Qt.CursorShape.PointingHandCursor)
        self.hdr.setStyleSheet(
            "QPushButton{text-align:left;padding:10px 14px;border:0;background:#212126;color:#f2f2f2;font-weight:650;border-radius:8px;}"
            "QPushButton:hover{background:#2b2b32;}"
        )
        self.hdr.clicked.connect(self.toggle)
        lay.addWidget(self.hdr)

        self.body = QWidget()
        bl = QVBoxLayout(self.body)
        bl.setContentsMargins(14, 8, 14, 10)
        bl.setSpacing(6)
        for text in rows:
            lb = QLabel(f"• {text}")
            lb.setStyleSheet("color:#c5cad4;font-size:13px;")
            bl.addWidget(lb)
        self.full_height = self.body.sizeHint().height() + 6
        self.body.setMaximumHeight(self.full_height)
        lay.addWidget(self.body)

        self.anim = QPropertyAnimation(self.body, b"maximumHeight", self)
        self.anim.setDuration(200)
        self.anim.setEasingCurve(QEasingCurve.Type.OutCubic)

    def toggle(self):
        self.expanded = not self.expanded
        self.hdr.setText(f"{'▾' if self.expanded else '▸'}  {self.title}")
        self.anim.stop()
        self.anim.setStartValue(self.body.maximumHeight())
        self.anim.setEndValue(self.full_height if self.expanded else 0)
        self.anim.start()
        self.on_status(f"{self.title} · 200 ms OutCubic {'展开' if self.expanded else '折叠'}")


# ---------------------------------------------------------------------------
# 5. EditableLabel（150 ms OutCubic 基线 +2 px QPainter 下划线）
# ---------------------------------------------------------------------------
class NativeEditableLabel(QWidget):
    def __init__(self, text: str, on_status):
        super().__init__()
        self.text = text
        self.on_status = on_status
        self.progress = 0.0
        self.setMinimumHeight(40)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        self.anim = QVariantAnimation(self)
        self.anim.setDuration(150)
        self.anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self.anim.valueChanged.connect(self._set_progress)

        self.editor = QLineEdit(text, self)
        self.editor.hide()
        self.editor.returnPressed.connect(lambda: self._finish_edit(True))

    def _set_progress(self, val):
        self.progress = float(val)
        self.update()

    def animate_underline(self, show: bool):
        self.anim.stop()
        self.anim.setStartValue(self.progress)
        self.anim.setEndValue(1.0 if show else 0.0)
        self.anim.start()
        self.on_status(f"EditableLabel · 150 ms OutCubic 下划线{'展开' if show else '收回'}")

    def enterEvent(self, event):  # noqa: N802
        if self.editor.isHidden():
            self.animate_underline(True)

    def leaveEvent(self, event):  # noqa: N802
        if self.editor.isHidden():
            self.animate_underline(False)

    def mousePressEvent(self, event):  # noqa: N802
        if event.button() == Qt.MouseButton.LeftButton:
            self.progress = 0.0
            self.editor.setGeometry(0, 4, self.width(), 32)
            self.editor.setText(self.text)
            self.editor.show()
            self.editor.setFocus()
            dot = self.text.rfind(".")
            self.editor.setSelection(0, dot if dot > 0 else len(self.text))
            self.on_status("进入编辑态 · 仅选中文件主干（不含扩展名）")

    def _finish_edit(self, save: bool):
        if save and self.editor.text().strip():
            self.text = self.editor.text().strip()
        self.editor.hide()
        self.update()
        self.on_status(f"文件名已保存：{self.text}")

    def paintEvent(self, event):  # noqa: N802
        if not self.editor.isHidden():
            return
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        font = QFont("Segoe UI", 13)
        font.setBold(True)
        p.setFont(font)
        fm = QFontMetrics(font)
        top = (self.height() - fm.height()) // 2
        baseline = top + fm.ascent()
        p.setPen(QColor("#f2f2f2"))
        p.drawText(2, baseline, self.text)

        if self.progress > 0.001:
            tw = fm.horizontalAdvance(self.text)
            p.setPen(QPen(QColor("#38bdf8"), 1.5))
            y = baseline + 2  # 对应源码 fm.ascent() + 2
            p.drawLine(QPointF(2, y), QPointF(2 + tw * self.progress, y))


# ---------------------------------------------------------------------------
# 6. ProgressToast（16 ms / 0.25 指数趋近 + 6 px 圆角底边 3 px 进度线）
# ---------------------------------------------------------------------------
class NativeProgressToast(QWidget):
    BAR_HEIGHT = 3
    CORNER_RADIUS = 6
    FILL_EASING = 0.25

    def __init__(self, on_status):
        super().__init__()
        self.on_status = on_status
        self.shown = 28.0
        self.target = 28.0
        self.state = "dl"
        self.title = "正在下载更新 v4.7.2 (28%)"
        self.sub = "琥珀色下载中 · 16 ms 指数趋近（0.25）"
        self.setMinimumSize(360, 74)

        self.timer = QTimer(self)
        self.timer.setInterval(16)
        self.timer.timeout.connect(self._tick)

    def set_state(self, state: str, pct: float):
        self.state = state
        self.target = pct
        self.title = {
            "dl": f"正在下载更新 v4.7.2 ({int(pct)}%)",
            "ready": "更新已就绪 · 点击重启安装",
            "fail": "更新下载失败 · 请重试",
        }[state]
        self.sub = {
            "dl": "琥珀色下载中 · 16 ms 指数趋近（0.25）",
            "ready": "绿色就绪 · 平滑补满 100%",
            "fail": "珊瑚红失败 · 立即停表满格",
        }[state]
        if state == "fail":
            self.shown = 100.0
            self.timer.stop()
            self.update()
        else:
            if not self.timer.isActive():
                self.timer.start()
            self._tick()
        self.on_status(self.title)

    def _tick(self):
        diff = self.target - self.shown
        if abs(diff) < 0.5:
            self.shown = self.target
            self.timer.stop()
        else:
            self.shown += diff * self.FILL_EASING
        self.update()

    def paintEvent(self, event):  # noqa: N802
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        rect = QRectF(self.rect()).adjusted(1, 1, -1, -1)
        path = QPainterPath()
        path.addRoundedRect(rect, self.CORNER_RADIUS, self.CORNER_RADIUS)
        p.setClipPath(path)

        p.fillRect(rect, QColor("#1b1f27"))
        p.setPen(QColor("#f2f2f2"))
        f1 = QFont("Segoe UI", 10)
        f1.setBold(True)
        p.setFont(f1)
        p.drawText(QRectF(16, 12, self.width() - 32, 22), Qt.AlignmentFlag.AlignLeft, self.title)

        p.setPen(QColor("#9aa3b2"))
        p.setFont(QFont("Segoe UI", 9))
        p.drawText(QRectF(16, 36, self.width() - 32, 20), Qt.AlignmentFlag.AlignLeft, self.sub)

        bar_color = {"dl": QColor("#d97706"), "ready": QColor("#16a34a"), "fail": QColor("#dc2626")}[self.state]
        bw = rect.width() * (self.shown / 100.0)
        p.fillRect(QRectF(rect.left(), rect.bottom() - self.BAR_HEIGHT + 1, bw, self.BAR_HEIGHT), bar_color)

        p.setClipping(False)
        p.setPen(QPen(QColor("#323846"), 1.0))
        p.drawRoundedRect(rect, self.CORNER_RADIUS, self.CORNER_RADIUS)


# ---------------------------------------------------------------------------
# 主工作台窗口（Uiverse 暗黑布局）
# ---------------------------------------------------------------------------
TAB_SLUGS = [
    ("popup-slide-stack", "9311 · 真桌面亚克力通知栈"),
    ("segmented-progress-easing", "9312 · 分段进度指数补间"),
    ("install-button-spinner", "9313 · 安装按钮双相旋转环"),
    ("setting-group-collapse", "9314 · 折叠设置分组 200ms"),
    ("editable-label-underline", "9315 · 文件名基线 +2px 下划线"),
    ("progress-toast-fill", "9316 · 底部进度提示条 0.25"),
]


class GhostQtMotionStudio(QMainWindow):
    def __init__(self, initial_tab: str = "popup-slide-stack"):
        super().__init__()
        self.setWindowTitle("Ghost Downloader 3 · 原生 PyQt6 动效工作台")
        self.resize(920, 580)
        self.setStyleSheet(
            """
            QMainWindow,QWidget{background:#080808;color:#f2f2f2;font-family:"Segoe UI","Microsoft YaHei",sans-serif;}
            QListWidget{background:#0f0f12;border:1px solid #24242a;border-radius:10px;padding:6px;outline:0;}
            QListWidget::item{padding:10px 12px;border-radius:8px;color:#c5cad4;margin:2px 0;}
            QListWidget::item:selected{background:#212126;color:#ffffff;font-weight:700;}
            QPushButton{background:#212126;color:#f2f2f2;border:1px solid #32323a;border-radius:8px;padding:8px 14px;font-weight:600;}
            QPushButton:hover{background:#2b2b32;}
            QPushButton#PrimaryBtn{background:#4f46e5;border-color:#6366f1;color:#ffffff;}
            QPushButton#PrimaryBtn:hover{background:#6366f1;}
            QComboBox{background:#212126;color:#f2f2f2;border:1px solid #32323a;border-radius:8px;padding:6px 10px;}
            QFrame#StageBox{background:#141418;border:1px solid #26262e;border-radius:14px;}
            """
        )

        central = QWidget()
        self.setCentralWidget(central)
        outer = QHBoxLayout(central)
        outer.setContentsMargins(18, 18, 18, 18)
        outer.setSpacing(16)

        self.nav = QListWidget()
        self.nav.setFixedWidth(248)
        for slug, label in TAB_SLUGS:
            item = QListWidgetItem(label)
            item.setData(Qt.ItemDataRole.UserRole, slug)
            self.nav.addItem(item)
        outer.addWidget(self.nav)

        right = QVBoxLayout()
        right.setSpacing(12)
        self.stack = QStackedWidget()
        right.addWidget(self.stack, 1)

        self.status_lbl = QLabel("就绪 · 原生 PyQt6 QPainter / QPropertyAnimation 实时运行")
        self.status_lbl.setStyleSheet("color:#98a0ae;font-size:12.5px;padding:6px 10px;background:#131317;border-radius:8px;")
        right.addWidget(self.status_lbl)
        outer.addLayout(right, 1)

        self.popups = PopupStackController(self.set_status)
        self._build_pages()

        self.nav.currentRowChanged.connect(self.stack.setCurrentIndex)
        idx = next((i for i, (s, _) in enumerate(TAB_SLUGS) if s == initial_tab), 0)
        self.nav.setCurrentRow(idx)

    def set_status(self, text: str):
        self.status_lbl.setText(text)

    def _wrap_page(self, title: str, desc: str, stage_widgets: list[QWidget], tool_buttons: list[QWidget]) -> QWidget:
        page = QWidget()
        lay = QVBoxLayout(page)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(12)

        h = QLabel(title)
        h.setStyleSheet("font-size:20px;font-weight:750;color:#f8fafc;")
        p = QLabel(desc)
        p.setWordWrap(True)
        p.setStyleSheet("color:#9ca3af;font-size:13px;")
        lay.addWidget(h)
        lay.addWidget(p)

        stage = QFrame()
        stage.setObjectName("StageBox")
        sl = QVBoxLayout(stage)
        sl.setContentsMargins(24, 24, 24, 24)
        sl.setSpacing(14)
        sl.addStretch(1)
        for w in stage_widgets:
            sl.addWidget(w, 0, Qt.AlignmentFlag.AlignHCenter)
        sl.addStretch(1)
        lay.addWidget(stage, 1)

        tools = QHBoxLayout()
        tools.setSpacing(8)
        for b in tool_buttons:
            tools.addWidget(b)
        tools.addStretch(1)
        lay.addLayout(tools)
        return page

    def _build_pages(self):
        # Page 1: PopupStack
        b_note = QPushButton("推送真实桌面通知浮窗")
        b_note.setObjectName("PrimaryBtn")
        b_note.clicked.connect(lambda: self.popups.push(False))
        b_task = QPushButton("推送长驻任务卡（沉底）")
        b_task.clicked.connect(lambda: self.popups.push(True))
        b_clear = QPushButton("关闭全部浮窗")
        b_clear.clicked.connect(lambda: (self.popups.dismiss_all(), self.set_status("已关闭全部桌面原生通知浮窗")))
        info = QLabel("点击下方按钮将在屏幕右下角生成真实无边框顶层 Qt 窗口。\n可直接在浮窗上向右拖拽超过 1/3 宽度关闭。")
        info.setAlignment(Qt.AlignmentFlag.AlignCenter)
        info.setStyleSheet("color:#cbd5e1;font-size:13.5px;background:transparent;")
        self.stack.addWidget(
            self._wrap_page(
                "PopupStack · 桌面原生亚克力通知栈（9311）",
                "复现 desktop_notification.py：333 ms 滑入、167 ms 滑出、250 ms 重排与无焦点顶层浮窗。",
                [info],
                [b_note, b_task, b_clear],
            )
        )

        # Page 2: SegmentedProgressBar
        self.seg_widget = SegmentedProgressWidget(self.set_status)
        self.seg_widget.setFixedWidth(440)
        b_step = QPushButton("推进 1 Hz 采样")
        b_step.setObjectName("PrimaryBtn")
        b_step.clicked.connect(self.seg_widget.step_sample)
        b_split = QPushButton("线程窃取拆分")
        b_split.clicked.connect(self.seg_widget.split_thread)
        cb_mode = QComboBox()
        cb_mode.addItems(["run", "pause", "err"])
        cb_mode.currentTextChanged.connect(self.seg_widget.set_mode)
        self.stack.addWidget(
            self._wrap_page(
                "SegmentedProgressBar · QPainter 分段进度补间（9312）",
                "复现 features/http_pack/cards.py：16 ms QTimer + FILL_EASING=0.25 指数生长与相邻区间融合。",
                [self.seg_widget],
                [b_step, b_split, cb_mode],
            )
        )

        # Page 3: InstallButton
        self.install_btn = NativeInstallButton(self.set_status)
        b_cycle = QPushButton("切换安装三态")
        b_cycle.setObjectName("PrimaryBtn")
        b_cycle.clicked.connect(self.install_btn.cycle)
        self.stack.addWidget(
            self._wrap_page(
                "InstallButton · 2000 ms 双相伸缩旋转环（9313）",
                "复现 install_button.py：QVariantAnimation 双相伸缩圆弧与 6 px 停止方块。",
                [self.install_btn],
                [b_cycle],
            )
        )

        # Page 4: CollapsibleSettingGroup
        self.card1 = CollapsibleSettingCard("下载引擎", ["最大并发线程数：32", "断点续传分片校验"], self.set_status)
        self.card1.setFixedWidth(440)
        self.card2 = CollapsibleSettingCard("外观与材质", ["Windows 11 Mica / Acrylic", "右下角原生通知栈"], self.set_status)
        self.card2.setFixedWidth(440)
        b_t1 = QPushButton("折叠/展开「下载引擎」")
        b_t1.setObjectName("PrimaryBtn")
        b_t1.clicked.connect(self.card1.toggle)
        b_t2 = QPushButton("折叠/展开「外观与材质」")
        b_t2.clicked.connect(self.card2.toggle)
        self.stack.addWidget(
            self._wrap_page(
                "CollapsibleSettingCardGroup · 200 ms OutCubic 折叠（9314）",
                "复现 setting_card_group.py：QPropertyAnimation(maximumHeight) 200 ms OutCubic 平滑收展。",
                [self.card1, self.card2],
                [b_t1, b_t2],
            )
        )

        # Page 5: EditableLabel
        self.ed_label = NativeEditableLabel("Ghost-Downloader-4.7.1.exe", self.set_status)
        self.ed_label.setFixedWidth(360)
        b_ul_on = QPushButton("展开 150 ms 下划线")
        b_ul_on.setObjectName("PrimaryBtn")
        b_ul_on.clicked.connect(lambda: self.ed_label.animate_underline(True))
        b_ul_off = QPushButton("收回下划线")
        b_ul_off.clicked.connect(lambda: self.ed_label.animate_underline(False))
        self.stack.addWidget(
            self._wrap_page(
                "EditableLabel · 基线 +2 px 下划线滑展（9315）",
                "复现 labels.py：悬停或点击按钮观察 150 ms OutCubic QPainter 下划线；点击文本进入编辑。",
                [self.ed_label],
                [b_ul_on, b_ul_off],
            )
        )

        # Page 6: ProgressToast
        self.toast_w = NativeProgressToast(self.set_status)
        self._toast_step = 0

        def next_toast():
            seq = [("dl", 42), ("dl", 84), ("ready", 100), ("fail", 100), ("dl", 20)]
            st, pct = seq[self._toast_step % len(seq)]
            self._toast_step += 1
            self.toast_w.set_state(st, pct)

        b_toast = QPushButton("推进更新进度 / 切状态")
        b_toast.setObjectName("PrimaryBtn")
        b_toast.clicked.connect(next_toast)
        self.stack.addWidget(
            self._wrap_page(
                "ProgressToast · 16 ms / 0.25 底部进度线（9316）",
                "复现 progress_toast.py：6 px 圆角裁切、3 px 底部进度条与琥珀/绿/红三态语义色。",
                [self.toast_w],
                [b_toast],
            )
        )

    def closeEvent(self, event):  # noqa: N802
        self.popups.dismiss_all()
        super().closeEvent(event)


def run_self_test(app: QApplication) -> dict:
    """无头/离屏模式下验证全部 6 项原生 Qt6 动效组件实例化、状态切换与离屏光栅渲染。"""
    win = GhostQtMotionStudio()
    win.show()
    app.processEvents()

    # 1. PopupStack: 推送与滑出
    p1 = win.popups.push(True)
    p2 = win.popups.push(False)
    app.processEvents()
    assert len(win.popups.items) == 2
    assert not p1.grab().isNull() and p1.width() == NativeAcrylicPopup.WIDTH
    win.popups.dismiss(p2, "self-test")
    app.processEvents()
    assert len(win.popups.items) == 1

    # 2. SegmentedProgressBar
    win.nav.setCurrentRow(1)
    before = len(win.seg_widget.segments)
    win.seg_widget.step_sample()
    win.seg_widget.split_thread()
    assert len(win.seg_widget.segments) == before + 1
    assert not win.seg_widget.grab().isNull()

    # 3. InstallButton
    win.nav.setCurrentRow(2)
    win.install_btn.cycle()
    assert win.install_btn.phase == "spin"
    win.install_btn.cycle()
    assert win.install_btn.phase == "det"
    win.install_btn.cycle()
    assert win.install_btn.phase == "idle"

    # 4. CollapsibleSettingGroup
    win.nav.setCurrentRow(3)
    win.card1.toggle()
    assert win.card1.expanded is False
    win.card1.toggle()
    assert win.card1.expanded is True

    # 5. EditableLabel
    win.nav.setCurrentRow(4)
    win.ed_label.animate_underline(True)
    app.processEvents()
    assert not win.ed_label.grab().isNull()

    # 6. ProgressToast
    win.nav.setCurrentRow(5)
    win.toast_w.set_state("ready", 100)
    assert win.toast_w.state == "ready"
    assert not win.toast_w.grab().isNull()

    pix = win.grab()
    assert not pix.isNull() and pix.width() > 0 and pix.height() > 0

    win.close()
    app.processEvents()
    from PyQt6.QtCore import PYQT_VERSION_STR, QT_VERSION_STR

    return {
        "status": "passed",
        "pyqt6": PYQT_VERSION_STR,
        "qt": QT_VERSION_STR,
        "platform": app.platformName(),
        "verified_tabs": [s for s, _ in TAB_SLUGS],
        "window_size": [pix.width(), pix.height()],
    }


def main():
    parser = argparse.ArgumentParser(description="Ghost Downloader 3 原生 PyQt6 交互动效工作台")
    parser.add_argument("--tab", default="popup-slide-stack", choices=[s for s, _ in TAB_SLUGS], help="启动时直达的动效标签页")
    parser.add_argument("--self-test", action="store_true", help="执行无头/离屏自检并输出 JSON 报告")
    args = parser.parse_args()

    app = QApplication(sys.argv)
    if args.self_test:
        report = run_self_test(app)
        print(json.dumps(report, ensure_ascii=False))
        return 0

    win = GhostQtMotionStudio(initial_tab=args.tab)
    win.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
