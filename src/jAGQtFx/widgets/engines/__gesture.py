# ==================================================================================
# src/jAGQtFx/widgets/canvas/engines/__gesture.py
# ==================================================================================
from PySide6.QtCore import QPoint, QRect, Qt
from PySide6.QtGui import QMouseEvent, QPen

# ==================================================================================
from ....contracts.widgets.__canvas import iCanvas
from ..canvas.__canvasBoundingBox import CanvasBoundingBox as BoundingBox


# ==================================================================================
class GestureEngine:
    """
    Decoupled engine handling all viewport mouse interactions,
    including canvas selections, box movements, resizing states, and cursor updates.
    """

    def __init__(self, canvas: iCanvas):
        self._canvas = canvas

    @property
    def canvas(self) -> iCanvas:
        return self._canvas

    def handleMousePress(self, event: QMouseEvent):
        self.canvas.setKeyModifiers(event.modifiers())
        if event.button() == Qt.MouseButton.LeftButton:
            self.canvas.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
            self.canvas.setFocus()

            # Handle hit tests for Delete/Copy badges on selected boxes
            for box in reversed(self.canvas.selectedBoxes):
                 lUiStart = self.canvas._mapFromSource(QPoint(box.left, box.top))
                 lHasAlt = bool(self.canvas.keyModifiers & Qt.KeyboardModifier.AltModifier)
                 if box.isDeleteHit(event.pos(), lUiStart, lHasAlt):
                     self.canvas._boundingBoxEngine.remove(box)
                     self.canvas.selectedBoxes.remove(box)
                     self.canvas.update()
                     return
                 elif box.isCopyHit(event.pos(), lUiStart, lHasAlt):
                     self.canvas.copySelected()
                     return

            lSourcePos = self.canvas._mapToSource(event.pos())
            lHasCtrl = bool(self.canvas.keyModifiers & Qt.KeyboardModifier.ControlModifier)
            lHasAlt = bool(self.canvas.keyModifiers & Qt.KeyboardModifier.AltModifier)

            # Check for resize handle hits (bottom-right corner)
            lHandleTolerance = max(4, int(8 / (self.canvas.zoom / 100.0)))
            for box in reversed(self.canvas.boundingBoxes):
                br_corner = box.rect.bottomRight()
                if abs(lSourcePos.x() - br_corner.x()) <= lHandleTolerance and abs(lSourcePos.y() - br_corner.y()) <= lHandleTolerance:
                    self.canvas.setResizingBox(box)
                    self.canvas.setResizeOffset(lSourcePos - br_corner)
                    return

            if not lHasAlt:
                lClickedBox = None
                for box in reversed(self.canvas.boundingBoxes):
                    if box.rect.contains(lSourcePos):
                        lClickedBox = box
                        break
                if lClickedBox:
                    if lHasCtrl:
                        if lClickedBox in self.canvas.selectedBoxes:
                            self.canvas.selectedBoxes.remove(lClickedBox)
                        else:
                            self.canvas.selectedBoxes.append(lClickedBox)
                    else:
                        if lClickedBox not in self.canvas.selectedBoxes:
                            self.canvas.setSelectedBoxes([lClickedBox])
                    if lClickedBox in self.canvas.selectedBoxes:
                        self.canvas.setIsMovingBoxes(True)
                        self.canvas.setMoveStartMousePos(lSourcePos)
                        self.canvas.setMoveInitialPositions([(b, b.left, b.top) for b in self.canvas.selectedBoxes])
                    self.canvas.update()
                    return

            if not lHasCtrl and not lHasAlt:
                self.canvas.selectedBoxes.clear()

            self.canvas.setSelectionStart(lSourcePos)
            self.canvas.setSelectionEnd(lSourcePos)
            if lHasAlt:
                self.canvas.setIsMultiSelecting(True)
            else:
                self.canvas.setIsSelecting(True)
            self.canvas.update()

    def handleMouseMove(self, event: QMouseEvent):
        self.canvas.setKeyModifiers(event.modifiers())
        for box in reversed(self.canvas.selectedBoxes):
            lUiStart = self.canvas._mapFromSource(QPoint(box.left, box.top))
            lHasAlt = bool(self.canvas.keyModifiers & Qt.KeyboardModifier.AltModifier)
            if box.isDeleteHit(event.pos(), lUiStart, lHasAlt) or box.isCopyHit(event.pos(), lUiStart, lHasAlt):
                self.canvas.setCursor(Qt.CursorShape.PointingHandCursor)
                return

        lSourcePos = self.canvas._mapToSource(event.pos())
        if self.canvas.resizingBox:
            lNewBr = lSourcePos - self.canvas.resizeOffset
            lNewWidth = max(5, lNewBr.x() - self.canvas.resizingBox.left)
            lNewHeight = max(5, lNewBr.y() - self.canvas.resizingBox.top)
            if self.canvas.resizingBox.left + lNewWidth <= self.canvas.image.width():
                self.canvas.resizingBox.width = lNewWidth
            if self.canvas.resizingBox.top + lNewHeight <= self.canvas.image.height():
                self.canvas.resizingBox.height = lNewHeight
            self.canvas.update()
            return

        if self.canvas.isMovingBoxes:
            lDeltaX = lSourcePos.x() - self.canvas.moveStartMousePos.x()
            lDeltaY = lSourcePos.y() - self.canvas.moveStartMousePos.y()
            lAllowedDeltaX = lDeltaX
            lAllowedDeltaY = lDeltaY
            for box, init_left, init_top in self.canvas.moveInitialPositions:
                lTargetLeft = init_left + lDeltaX
                lTargetTop = init_top + lDeltaY
                if lTargetLeft < 0:
                    lAllowedDeltaX = max(lAllowedDeltaX, -init_left)
                if lTargetLeft + box.width > self.canvas.image.width():
                    lAllowedDeltaX = min(lAllowedDeltaX, self.canvas.image.width() - init_left - box.width)
                if lTargetTop < 0:
                    lAllowedDeltaY = max(lAllowedDeltaY, -init_top)
                if lTargetTop + box.height > self.canvas.image.height():
                    lAllowedDeltaY = min(lAllowedDeltaY, self.canvas.image.height() - init_top - box.height)
            for box, init_left, init_top in self.canvas.moveInitialPositions:
                box.left = init_left + lAllowedDeltaX
                box.top = init_top + lAllowedDeltaY
            self.canvas.update()
            return

        if self.canvas.isSelecting or self.canvas.isMultiSelecting:
            self.canvas.setSelectionEnd(lSourcePos)
            self.canvas.update()
            return

        lHandleTolerance = max(4, int(8 / (self.canvas.zoom / 100.0)))
        hovering_resize = False
        hovering_box = False
        for box in reversed(self.canvas.boundingBoxes):
            if abs(lSourcePos.x() - box.rect.bottomRight().x()) <= lHandleTolerance and abs(lSourcePos.y() - box.rect.bottomRight().y()) <= lHandleTolerance:
                hovering_resize = True
                break
            elif box.rect.contains(lSourcePos):
                hovering_box = True
                break

        if hovering_resize:
            self.canvas.setCursor(Qt.CursorShape.SizeBDiagCursor)
        elif hovering_box:
            self.canvas.setCursor(Qt.CursorShape.SizeAllCursor)
        else:
            self.canvas.setCursor(Qt.CursorShape.ArrowCursor)

    def handleMouseRelease(self, event: QMouseEvent):
        self.canvas.setKeyModifiers(event.modifiers())
        if event.button() == Qt.MouseButton.LeftButton:
            if self.canvas.resizingBox:
                self.canvas.setResizingBox(None)
                self.canvas.update()
                return
            if self.canvas.isMovingBoxes:
                self.canvas.setIsMovingBoxes(False)
                self.canvas.clearMoveInitialPositions()
                self.canvas.update()
                return
            if self.canvas.isMultiSelecting:
                self.canvas.setIsMultiSelecting(False)
                if self.canvas.selectionStart and self.canvas.selectionEnd:
                    x1 = min(self.canvas.selectionStart.x(), self.canvas.selectionEnd.x())
                    y1 = min(self.canvas.selectionStart.y(), self.canvas.selectionEnd.y())
                    w = abs(self.canvas.selectionStart.x() - self.canvas.selectionEnd.x())
                    h = abs(self.canvas.selectionStart.y() - self.canvas.selectionEnd.y())
                    marquee_rect = QRect(x1, y1, w, h)
                    for box in self.canvas.boundingBoxes:
                        if marquee_rect.contains(box.rect):
                            if box not in self.canvas.selectedBoxes:
                                self.canvas.selectedBoxes.append(box)
                self.canvas.setSelectionStart(None)
                self.canvas.setSelectionEnd(None)
                self.canvas.update()
                return
            if self.canvas.isSelecting:
                self.canvas.setIsSelecting(False)
                width = abs(self.canvas.selectionStart.x() - self.canvas.selectionEnd.x())
                height = abs(self.canvas.selectionStart.y() - self.canvas.selectionEnd.y())
                if width > 4 and height > 4:
                     lBox = BoundingBox(
                         left=min(self.canvas.selectionStart.x(), self.canvas.selectionEnd.x()),
                         top=min(self.canvas.selectionStart.y(), self.canvas.selectionEnd.y()),
                         width=width,
                         height=height,
                     )
                     lBox.Pen = QPen(self.canvas.drawPen)
                     self.canvas._boundingBoxEngine.add(lBox, isSelected=True)
                     self.canvas.selectedBoxes.append(lBox)
                self.canvas.update()
