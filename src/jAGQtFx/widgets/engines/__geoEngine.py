# ==================================================================================
# src/jAGQtFx/widgets/canvas/engines/__geoEngine.py
# ==================================================================================
from PySide6.QtCore import QPoint, QRect, Qt
from PySide6.QtGui import QColor, QPainter, QPen

# ==================================================================================
from ....contracts.widgets.__canvas import iCanvas
from ..canvas.__canvasBoundingBox import CanvasBoundingBox


# ==================================================================================
class GeoEngine:
    def __init__(self, canvas: iCanvas):
        self._canvas = canvas

    @property
    def canvas(self) -> iCanvas:
        return self._canvas

    def mapToSource(self, uiPoint: QPoint) -> QPoint:
        if not self.canvas.image or self.canvas.image.isNull(): return QPoint(0, 0)

        scale = self.canvas.zoom / 100.0
        sourceX = max(0, min(self.canvas.image.width(), (uiPoint.x() - self.canvas.offset.x()) / scale))
        sourceY = max(0, min(self.canvas.image.height(), (uiPoint.y() - self.canvas.offset.y()) / scale))
        return QPoint(int(sourceX), int(sourceY))

    def mapFromSource(self, sourcePoint: QPoint) -> QPoint:
        if not self.canvas.image or self.canvas.image.isNull():
            return QPoint(0, 0)
        scale = self.canvas.zoom / 100.0
        uiX = (sourcePoint.x() * scale) + self.canvas.offset.x()
        uiY = (sourcePoint.y() * scale) + self.canvas.offset.y()
        return QPoint(int(uiX), int(uiY))

    def render(self, painter: QPainter, event):
        # 1. Render all existing bounding boxes
        for idx, box in enumerate(self.canvas.boundingBoxes):
            lUiStart = self.mapFromSource(QPoint(box.left, box.top))
            lUiEnd = self.mapFromSource(QPoint(box.left + box.width, box.top + box.height))
            lRect = QRect(lUiStart, lUiEnd)
            box.draw(painter, lRect, idx, self.canvas.keyModifiers, selected=(box in self.canvas.selectedBoxes))

        # 2. Render active dragging/marquee selections if they exist
        if self.canvas.selectionStart and self.canvas.selectionEnd:
            lRect = QRect(self.mapFromSource(self.canvas.selectionStart), self.mapFromSource(self.canvas.selectionEnd))
            if self.canvas.isMultiSelecting:
                painter.setPen(self.canvas.multiSelectPen)
                painter.drawRect(lRect)
                painter.fillRect(lRect, self.canvas.multiSelectOverlayColor)

            elif self.canvas.isSelecting:
                painter.setPen(self.canvas.drawPen)
                painter.drawRect(lRect)
                painter.fillRect(lRect, self.canvas.overlayColor)
