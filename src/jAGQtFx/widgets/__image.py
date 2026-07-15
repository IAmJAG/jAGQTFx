# ==================================================================================
import os

# ==================================================================================
from PySide6.QtCore import QPoint, QSize, Qt, Signal
from PySide6.QtGui import QColor, QImage, QPainter, QPaintEvent, QPalette, QPixmap, QResizeEvent
from PySide6.QtWidgets import QLabel

# ==================================================================================
from torch import Tensor

# ==================================================================================
from jAGQtFx.workflow import orderedWorkflow

# ==================================================================================
from ..invoker import Invoker


# ==================================================================================
@orderedWorkflow(["initializeInvoker", "setupUI"])
class Image(QLabel, Invoker):
    onResize: Signal = Signal(QSize)
    def __init__(self, bg: str | QColor = "lightgray", *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self._image: QPixmap = None
        self._zoom: float = 100.0
        self._offset: QPoint = QPoint(0, 0)
        self._backgroundColor: str | QColor = bg

    def setBackgroundColor(self, colorName: str):
        pal = self.palette()
        pal.setColor(QPalette.ColorRole.Window, QColor(colorName))
        self.setPalette(pal)
        self.update()

    def setupUI(self):
        if self.InvokeRequired: return self.invoke()        
        self.setAutoFillBackground(True)
        self.setBackgroundColor(self._backgroundColor)

#region PROPERTIES
    @property
    def zoom(self) -> float:
        return self._zoom

    @zoom.setter
    def zoom(self, value: float):
        self._zoom = max(0.1, value)
        self.update()

    @property
    def offset(self) -> QPoint:
        return self._offset

    @offset.setter
    def offset(self, value: QPoint ):
        if isinstance(value, QPoint):
            self._offset = value
            self.update()

    @property
    def image(self) -> QPixmap:
        return self._image

    @image.setter
    def image(self, value: QPixmap | QImage | str | Tensor | None):
        if self.InvokeRequired: return self.invoke(value)
        if value is None:
            self._image = None
            self.resetView()
            self.update()
            return

        if isinstance(value, str):
            if os.path.exists(value):
                pixmap = QPixmap(value)
            else:
                return
            
        elif isinstance(value, QImage):
            pixmap = QPixmap.fromImage(value)

        elif isinstance(value, QPixmap):
            pixmap = value

        else:
            raise TypeError("Expected str, QImage, or QPixmap.")                
        
        self._image = pixmap

        if self._image is None or not self._image.isNull(): self.resetView()
        self.update()      

#endregion

    def resizeEvent(self, event: QResizeEvent):    
        self.blockSignals(True)
        self.onResize.emit(event.size())
        self.blockSignals(False)

#region LOGIC
    def resetView(self):
        if self._image is None or self._image.isNull():
            self.setPixmap(QPixmap())
            return

        # Calculate Zoom to Fit
        wRatio = self.width() / self._image.width()
        hRatio = self.height() / self._image.height()
        fitRatio = min(wRatio, hRatio)

        self._zoom = fitRatio * 100.0

        # Calculate Offset to Center
        sWidth = self._image.width() * fitRatio
        sHeight = self._image.height() * fitRatio

        cx = int((self.width() - sWidth) / 2)
        cy = int((self.height() - sHeight) / 2)
        self._offset = QPoint(cx, cy)        

    def paintEvent(self, event: QPaintEvent):
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)

        if self._image is None or self._image.isNull():
            painter.fillRect(self.rect(), Qt.GlobalColor.lightGray)

        else:
            tWidth = self._image.width() * (self._zoom / 100.0)
            tHeight = self._image.height() * (self._zoom / 100.0)
            scaledPixmap = self._image.scaled(
                int(tWidth), int(tHeight), 
                Qt.AspectRatioMode.KeepAspectRatio, 
                Qt.TransformationMode.SmoothTransformation
            )

            painter.drawPixmap(self._offset, scaledPixmap)

        painter.end()
#endregion