# ==================================================================================
# src/jAGQtFx/widgets/canvas/__canvas.py
# ==================================================================================
# ==================================================================================
from PySide6.QtCore import QPoint, Qt, Signal
from PySide6.QtGui import QColor, QKeyEvent, QMouseEvent, QPainter, QPen

from jAGQtFx.widgets import Image

# ==================================================================================
from .__canvasBoundingBox import CanvasBoundingBox as BoundingBox
from .__defaults import (
    DEFAULT_MULTISELECT_OVERLAY_COLOR,
    DEFAULT_MULTISELECT_PEN_COLOR,
    DEFAULT_MULTISELECT_PEN_STYLE,
    DEFAULT_MULTISELECT_PEN_WIDTH,
    DEFAULT_OVERLAY_COLOR,
    DEFAULT_PEN_COLOR,
    DEFAULT_PEN_STYLE,
    DEFAULT_PEN_WIDTH,
)
from .engines import ClipboardEngine, GeoEngine, GestureEngine, MenuEngine, MutationEngine
from .engines.__boundingBoxesEngine import boundingBoxesEngine


# ==================================================================================
class Canvas(Image):
    onBoundingBoxAdded = Signal(BoundingBox)
    onBoundingBoxDeleted = Signal(BoundingBox)
    onBoundingBoxModified = Signal(BoundingBox)
    onBoundingBoxMoved = Signal(BoundingBox)
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # --------------------------------------------------------------------------
        # 1. Engine Infrastructure Attachment Block
        # --------------------------------------------------------------------------
        self._geometryEngine = GeoEngine(self)
        self._clipboardEngine = ClipboardEngine(self)
        self._mutationEngine = MutationEngine(self)
        self._gestureEngine = GestureEngine(self)
        self._menuEngine = MenuEngine(self, self._mutationEngine, self._clipboardEngine)
        self._boundingBoxEngine = boundingBoxesEngine()
        
        # Connect bounding box engine callbacks to emit signals
        self._boundingBoxEngine.registerCallback("ON_ADD", self.onBoundingBoxAdded.emit)
        self._boundingBoxEngine.registerCallback("ON_REMOVE", self.onBoundingBoxDeleted.emit)
        self._boundingBoxEngine.registerCallback("ON_UPDATE", self.onBoundingBoxModified.emit)

        # --------------------------------------------------------------------------
        # 2. Internal State Tracking Properties
        # --------------------------------------------------------------------------
        self._selectedBoxes: list[BoundingBox] = list[BoundingBox]()

        self._selectionStart: QPoint | None = None
        self._selectionEnd: QPoint | None = None
        self._isSelecting: bool = False
        self._isMultiSelecting: bool = False

        self._modifiers = Qt.KeyboardModifier.NoModifier

        self._resizingBox: BoundingBox | None = None
        self._resizeOffset: QPoint = QPoint(0, 0)

        self._isMovingBoxes: bool = False
        self._moveStartMousePos: QPoint = QPoint(0, 0)
        self._moveInitialPositions: list[tuple[BoundingBox, int, int]] = []

        self._clipboardBoxes: list[BoundingBox] = []

        # --------------------------------------------------------------------------
        # 3. Presentation Customization Assignments
        # --------------------------------------------------------------------------
        self._drawPen = QPen(DEFAULT_PEN_COLOR, DEFAULT_PEN_WIDTH, DEFAULT_PEN_STYLE)
        self._overlayColor = DEFAULT_OVERLAY_COLOR

        self._multiSelectPen = QPen(DEFAULT_MULTISELECT_PEN_COLOR, DEFAULT_MULTISELECT_PEN_WIDTH, DEFAULT_MULTISELECT_PEN_STYLE)
        self._multiSelectOverlayColor = DEFAULT_MULTISELECT_OVERLAY_COLOR

        # --------------------------------------------------------------------------
        # 4. Input Registration and Event Routings
        # --------------------------------------------------------------------------
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.customContextMenuRequested.connect(self._menuEngine.showContextMenu)

    # region [iCanvas INTERFACE PROPERTIES & GETTERS/SETTERS]
    @property
    def drawPen(self) -> QPen:
        return self._drawPen

    @drawPen.setter
    def drawPen(self, pen: QPen):
        self._drawPen = pen
        self.update()

    @property
    def drawStyle(self) -> Qt.PenStyle:
        return self._drawPen.style()

    @drawStyle.setter
    def drawStyle(self, style: Qt.PenStyle):
        self._drawPen.setStyle(style)
        self.update()

    @property
    def drawingWidth(self) -> int:
        return self._drawPen.width()

    @drawingWidth.setter
    def drawingWidth(self, width: int):
        self._drawPen.setWidth(width)
        self.update()

    @property
    def drawColor(self) -> QColor:
        return self._drawPen.color()

    @drawColor.setter
    def drawColor(self, color: str | QColor):
        if isinstance(color, str):
            color = QColor(color)
        self._drawPen.setColor(color)
        self.update()

    @property
    def overlayColor(self) -> QColor:
        return self._overlayColor

    @overlayColor.setter
    def overlayColor(self, color: str | QColor):
        if isinstance(color, str):
            color = QColor(color)
        self._overlayColor = color
        self.update()

    @property
    def boundingBoxes(self) -> list[BoundingBox]:
        return list(self._boundingBoxEngine._boxes.values())

    @property
    def selectedBoxes(self) -> list[BoundingBox]:
        return self._selectedBoxes

    def setSelectedBoxes(self, boxes: list[BoundingBox]):
        self._selectedBoxes = boxes

    @property
    def keyModifiers(self) -> Qt.KeyboardModifier:
        return self._modifiers

    def setKeyModifiers(self, modifiers: Qt.KeyboardModifier):
        self._modifiers = modifiers

    @property
    def selectionStart(self) -> QPoint | None:
        return self._selectionStart

    def setSelectionStart(self, point: QPoint | None):
        self._selectionStart = point

    @property
    def selectionEnd(self) -> QPoint | None:
        return self._selectionEnd

    def setSelectionEnd(self, point: QPoint | None):
        self._selectionEnd = point

    @property
    def isMultiSelecting(self) -> bool:
        return self._isMultiSelecting

    def setIsMultiSelecting(self, state: bool):
        self._isMultiSelecting = state

    @property
    def isSelecting(self) -> bool:
        return self._isSelecting

    def setIsSelecting(self, state: bool):
        self._isSelecting = state

    @property
    def resizingBox(self) -> BoundingBox | None:
        return self._resizingBox

    def setResizingBox(self, box: BoundingBox | None):
        self._resizingBox = box

    @property
    def resizeOffset(self) -> QPoint:
        return self._resizeOffset

    def setResizeOffset(self, offset: QPoint):
        self._resizeOffset = offset

    @property
    def isMovingBoxes(self) -> bool:
        return self._isMovingBoxes

    def setIsMovingBoxes(self, state: bool):
        self._isMovingBoxes = state

    @property
    def moveStartMousePos(self) -> QPoint:
        return self._moveStartMousePos

    def setMoveStartMousePos(self, pos: QPoint):
        self._moveStartMousePos = pos

    @property
    def moveInitialPositions(self) -> list[tuple[BoundingBox, int, int]]:
        return self._moveInitialPositions

    def setMoveInitialPositions(self, positions: list[tuple[BoundingBox, int, int]]):
        self._moveInitialPositions = positions

    def clearMoveInitialPositions(self):
        self._moveInitialPositions.clear()

    @property
    def multiSelectPen(self) -> QPen:
        return self._multiSelectPen

    @property
    def multiSelectOverlayColor(self) -> QColor:
        return self._multiSelectOverlayColor

    @property
    def clipboardBoxes(self) -> list[BoundingBox]:
        return self._clipboardBoxes

    @clipboardBoxes.setter
    def clipboardBoxes(self, boxes: list[BoundingBox]):
        self._clipboardBoxes = boxes

    # endregion

    # region [ENGINE INTERFACE BRIDGE ROUTINGS]
    def _mapToSource(self, uiPoint: QPoint) -> QPoint:
        return self._geometryEngine.mapToSource(uiPoint)

    def _mapFromSource(self, sourcePoint: QPoint) -> QPoint:
        return self._geometryEngine.mapFromSource(sourcePoint)

    def deleteSelected(self):
        self._clipboardEngine.deleteSelected()

    def copySelected(self):
        self._clipboardEngine.copySelected()

    def pasteSelected(self):
        self._clipboardEngine.pasteSelected()

    # endregion

    # region [WIDGET EVENT HANDLERS CONDUIT PASS-THROUGH]
    def mousePressEvent(self, event: QMouseEvent):
        self._gestureEngine.handleMousePress(event)

    def mouseMoveEvent(self, event: QMouseEvent):
        self._gestureEngine.handleMouseMove(event)

    def mouseReleaseEvent(self, event: QMouseEvent):
        self._gestureEngine.handleMouseRelease(event)

    def keyPressEvent(self, event: QKeyEvent):
        self._modifiers = event.modifiers()
        lHasCtrl = bool(self._modifiers & Qt.KeyboardModifier.ControlModifier)
        lHasShift = bool(self._modifiers & Qt.KeyboardModifier.ShiftModifier)

        if event.key() == Qt.Key.Key_Alt:
            self.update()

        if lHasCtrl and event.key() == Qt.Key.Key_C:
            self.copySelected()
            event.accept()
            return
        elif lHasCtrl and event.key() == Qt.Key.Key_V:
            self.pasteSelected()
            event.accept()
            return
        elif event.key() in [Qt.Key.Key_D, Qt.Key.Key_Delete]:
            self.deleteSelected()
            event.accept()
            return

        if self._mutationEngine.moveOrResizeSelectedBoxes(event, lHasCtrl, lHasShift):
            event.accept()
            return

        super().keyPressEvent(event)

    def keyReleaseEvent(self, event: QKeyEvent):
        self._modifiers = event.modifiers()
        if event.key() == Qt.Key.Key_Alt:
            self.update()
        super().keyReleaseEvent(event)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.update()

    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        self._geometryEngine.render(painter, event)
        painter.end()

    # endregion

    # region [BOUNDING BOX ENGINE]
    def addBoundingBox(self, box: BoundingBox):
        self._boundingBoxEngine.add(box, True)
        self.update()

    def removeBoundingBox(self, box: BoundingBox):
        self._boundingBoxEngine.remove(box)
        self.update()
    # endregion