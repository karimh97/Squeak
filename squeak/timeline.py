"""Shared live and final exploration plot, drawn from the scorer's event log."""

from html import escape
from math import ceil

from PySide6.QtCore import QIODevice, QRectF, QSaveFile, QSizeF, Qt
from PySide6.QtGui import QColor, QPageSize, QPainter, QPdfWriter
from PySide6.QtWidgets import QFrame, QScrollArea, QToolTip, QWidget

from .theme import LIGHT, manager


def track_color(index):
    colors = ("#4285F4", "#00B585", "#E99832", "#AA78E8", "#E45E82", "#23AAC7")
    if index < len(colors):
        return QColor(colors[index])
    return QColor.fromHsv((index * 137) % 360, 170, 208)


def intervals(scorer, now):
    active = {}
    for event in scorer.events:
        if event.event_type == "start":
            active[event.object_name] = event.t
        else:
            yield event.object_name, active.pop(event.object_name), event.t
    for name, start in active.items():
        yield name, start, now


class Timeline(QScrollArea):
    def __init__(self):
        super().__init__()
        self.setWidgetResizable(True)
        self.setFrameShape(QFrame.NoFrame)
        self.setObjectName("ObjectScroll")
        self.plot = Plot()
        self.setWidget(self.plot)

    def load(self, scorer):
        self.plot.scorer = scorer
        height = 32 + len(scorer.objects) * 26
        self.plot.setMinimumHeight(height)
        self.setFixedHeight(min(height, 136))
        self.verticalScrollBar().setValue(0)
        self.plot.update()


class Plot(QWidget):
    def __init__(self):
        super().__init__()
        self.scorer = None
        self.hits = []
        self.setMouseTracking(True)

    def mouseMoveEvent(self, event):
        for rect, name, start, end in self.hits:
            if rect.contains(event.position()):
                QToolTip.showText(event.globalPosition().toPoint(),
                                  f"<b>{escape(name)}</b><br>{start:.3f} to {end:.3f} s"
                                  f"<br>Duration: {end - start:.3f} s", self)
                return
        QToolTip.hideText()

    def paintEvent(self, event):
        if self.scorer:
            with QPainter(self) as painter:
                self.hits = self.draw(painter, self.width(), manager().palette())

    def save_pdf(self, path):
        output = QSaveFile(str(path))
        if not output.open(QIODevice.WriteOnly):
            raise OSError(output.errorString())
        pdf = QPdfWriter(output)
        pdf.setResolution(96)
        pdf.setPageSize(QPageSize(QSizeF(780, self.minimumHeight() * .75 + 90),
                                  QPageSize.Point))
        with QPainter(pdf) as painter:
            painter.translate(12, 22)
            self.draw(painter, pdf.width() - 24, LIGHT)
        del pdf
        if not output.commit():
            raise OSError(output.errorString())

    def draw(self, p, width, palette):
        s = self.scorer
        now = s.now()
        span = s.duration or max(60, ceil(now / 60) * 60)
        left, right = 146, width - 36
        bottom = len(s.objects) * 26 + 5
        scale = (right - left) / span
        p.fillRect(0, 0, width, bottom + 27, QColor(palette.surface))
        font = p.font()
        font.setPixelSize(13)
        p.setFont(font)
        rows = {}
        for i, obj in enumerate(s.objects):
            y = 5 + i * 26
            rows[obj.name] = (y, track_color(i))
            p.setPen(QColor(palette.text))
            label = p.fontMetrics().elidedText(obj.name, Qt.ElideRight, left - 18)
            p.drawText(4, y + 18, label)
            p.fillRect(QRectF(left, y + 6, right - left, 14), QColor(palette.surface_2))
        step = next(x for x in (1, 2, 5, 10, 15, 30, 60, 120, 300, 600, 1200, 1800, 3600)
                    if x >= span / 7 or x == 3600)
        ticks = [t for t in range(0, int(span), step) if (span - t) * scale > 60]
        for t in [*ticks, int(span)]:
            x = round(left + t * scale)
            p.setPen(QColor(palette.border))
            p.drawLine(x, 3, x, bottom)
            p.setPen(QColor(palette.text_2))
            p.drawText(QRectF(x - 35, bottom, 70, 24), Qt.AlignCenter,
                       f"{t // 60}:{t % 60:02d}")
        hits = []
        for name, start, end in intervals(s, now):
            y, color = rows[name]
            rect = QRectF(left + start * scale, y + 6, max(1, (end - start) * scale), 14)
            p.fillRect(rect, color)
            hits.append((rect, name, start, end))
        x = round(left + now * scale)
        p.setPen(QColor(palette.text))
        p.drawLine(x, 0, x, bottom)
        p.fillRect(x - 2, 0, 5, 4, QColor(palette.text))
        return hits
