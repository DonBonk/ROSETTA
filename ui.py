# ui.py
# -----
# PyQt5 overlay window for rendering translated text
# PyQt5 docs: https://www.riverbankcomputing.com/static/Docs/PyQt5/ (turn0search1)

# realtime_translator_overlay/ui.py
import sys
from PySide6.QtWidgets import QWidget, QApplication
from PySide6.QtGui import QPainter, QFont, QPen, QColor
from PySide6.QtCore import Qt, QTimer

class Overlay(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.text = ''
        self.resize(500, 200)

        # allow dragging the window\        
        self.drag_pos = None

        # repaint timer
        timer = QTimer(self)
        timer.timeout.connect(self.update)
        timer.start(100)

    def paintEvent(self, event):
        painter = QPainter(self)
        rect = self.rect()

        # 1) Draw green frame
        pen = QPen()
        pen.setWidth(3)                         # Frame thickness
        pen.setColor(QColor(0, 255, 0))         # Bright green
        painter.setPen(pen)
        painter.drawRect(rect.adjusted(1, 1, -1, -1))
        
        # 2) Draw translated text inside the frame
        painter.setFont(QFont('Arial', 16))
        painter.setPen(QColor(0, 255, 255))   # White text for contrast
        painter.drawText(self.rect(), Qt.AlignCenter, self.text)

    def update_text(self, new_text):
        self.text = new_text

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_pos = event.globalPos() - self.frameGeometry().topLeft()

    def mouseMoveEvent(self, event):
        if self.drag_pos:
            self.move(event.globalPos() - self.drag_pos)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    overlay = Overlay()
    overlay.show()
    sys.exit(app.exec_())