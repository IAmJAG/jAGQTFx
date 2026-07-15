# ==================================================================================
# src/jAGQtFx/widgets/canvas/__canvasBoundingBox.py
# ==================================================================================
from PySide6.QtCore import QPoint, QRect, Qt
from PySide6.QtGui import QColor, QPainter, QPen

# ==================================================================================
from ...drawing.__boundingBox import BoundingBox
from .__defaults import (
    DEFAULT_COPY_BG_COLOR,
    DEFAULT_DELETE_BG_COLOR,
    DEFAULT_INDEX_BG_COLOR,
    DEFAULT_OVERLAY_COLOR,
    DEFAULT_PEN_COLOR,
    DEFAULT_PEN_STYLE,
    DEFAULT_PEN_WIDTH,
    DEFAULT_TEXT_COLOR,
)


# ==================================================================================
class CanvasBoundingBox(BoundingBox):
    def __init__(self, left, top, width, height):
        super().__init__(left, top, width, height)       
        self._pen = QPen(DEFAULT_PEN_COLOR)
        self._pen.setWidth(DEFAULT_PEN_WIDTH)
        self._pen.setStyle(DEFAULT_PEN_STYLE)

        self._overlayColor = DEFAULT_OVERLAY_COLOR

#region [PROPERTIES]
    @property
    def Pen(self) -> QPen:
        return self._pen
    
    @Pen.setter
    def Pen(self, pen: QPen):
        self._pen = pen

    @property
    def color(self) -> QColor:
        return self._pen.color()
    
    @color.setter
    def color(self, color: QColor):
        self._pen.setColor(color)

    @property
    def style(self) -> Qt.PenStyle:
        return self._pen.style()
    
    @style.setter
    def style(self, style: Qt.PenStyle):
        self._pen.setStyle(style)
#endregion

    def _getButtonRects(self, topLeft: QPoint, hasAlt: bool) -> tuple[QRect | None, QRect, QRect]:        
        btnW, btnH = 16, 16

        if hasAlt:
            idxBtn = QRect(topLeft.x() + 2, topLeft.y() - 2 - btnH, btnW, btnH)
            delBtn = QRect(topLeft.x() + 2 + btnW + 2, topLeft.y() - 2 - btnH, btnW, btnH)
            copBtn = QRect(topLeft.x() + 2 + (btnW * 2) + 4, topLeft.y() - 2 - btnH, btnW, btnH)

        else:
            idxBtn = None
            delBtn = QRect(topLeft.x() + 2, topLeft.y() - 2 - btnH, btnW, btnH)
            copBtn = QRect(topLeft.x() + 2 + btnW + 2, topLeft.y() - 2 - btnH, btnW, btnH)
        
        return idxBtn, delBtn, copBtn
    
    def _drawIndicator(self, painter: QPainter, rect: QRect, bg: QColor, fg: QColor, text: str):
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(bg)
        painter.drawRect(rect)
        painter.setPen(fg)
        painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, text)

    def isDeleteHit(self, pos: QPoint, topLeft: QPoint, hasAlt: bool) -> bool:
        _, delRect, _ = self._getButtonRects(topLeft, hasAlt)
        return delRect.contains(pos)
    
    def isCopyHit(self, pos: QPoint, topLeft: QPoint, hasAlt: bool) -> bool:
        _, _, copRect = self._getButtonRects(topLeft, hasAlt)
        return copRect.contains(pos)

    def draw(
        self, painter: QPainter, 
        rect: QRect, idx: int, 
        modifiers: Qt.KeyboardModifier = Qt.KeyboardModifier.NoModifier, 
        selected: bool = False
    ):
        idx = idx + 1
        painter.setPen(self._pen)

        # draw boundingbox
        painter.drawRect(rect)
        lLineWidth = self._pen.width()        
        oRect: QRect = rect.adjusted(lLineWidth, lLineWidth, -lLineWidth, -lLineWidth)
        if selected:
            painter.fillRect(oRect, self._overlayColor.darker(300))
            painter.setBrush(self._pen.color())
            painter.drawEllipse(rect.bottomRight(), 3, 3)
            painter.setBrush(Qt.BrushStyle.NoBrush)

        else:
            painter.fillRect(oRect, self._overlayColor)

        # draw buttons
        lHasAlt = bool(modifiers & Qt.KeyboardModifier.AltModifier)
        idxRect, delRect, copRect = self._getButtonRects(rect.topLeft(), lHasAlt)        
        
        totalW: int = 0
        if idxRect and lHasAlt:
            totalW = idxRect.width() + 2
            self._drawIndicator(painter, idxRect, DEFAULT_INDEX_BG_COLOR, DEFAULT_TEXT_COLOR, str(idx))        
        
        if selected or lHasAlt:
            totalW += delRect.width() + 2 + copRect.width() + 2
            if totalW <= rect.width():
                self._drawIndicator(painter, delRect, DEFAULT_DELETE_BG_COLOR, DEFAULT_TEXT_COLOR, "-")
                self._drawIndicator(painter, copRect, DEFAULT_COPY_BG_COLOR, DEFAULT_TEXT_COLOR, "c")

    def __repr__(self) -> str:
        return f"CanvasBoundingBox(left={self._left}, top={self._top}, width={self._width}, height={self._height})"