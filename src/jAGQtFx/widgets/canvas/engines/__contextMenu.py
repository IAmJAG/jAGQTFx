# ==================================================================================
# src/jAGQtFx/widgets/canvas/engines/__contextMenu.py
# ==================================================================================
from PySide6.QtCore import QPoint, Qt
from PySide6.QtGui import QAction
from PySide6.QtWidgets import QMenu

# ==================================================================================
from ....contracts.widgets.__canvas import iCanvas


class MenuEngine:
    def __init__(self, canvas: iCanvas, mutation_engine, clipboard_engine):
        self._canvas: iCanvas = canvas
        self._mutationEngine = mutation_engine
        self._clipboardEngine = clipboard_engine

    @property
    def canvas(self) -> iCanvas:
        return self._canvas

    def showContextMenu(self, pos: QPoint):
        lSourcePos = self.canvas._mapToSource(pos)
        lClickedBox = None
        for box in reversed(self.canvas.boundingBoxes):
            if box.rect.contains(lSourcePos):
                lClickedBox = box
                break
        if not lClickedBox:
            return

        if lClickedBox not in self.canvas.selectedBoxes:
            self.canvas.setSelectedBoxes([lClickedBox])
            self.canvas.update()

        # Generate Contextual Layout
        menu = QMenu(self.canvas)
        actSelect = QAction("Select All", menu)
        actFront = QAction("Bring to Front (Top)", menu)
        actStepForward = QAction("Step Forward", menu)
        actStepBackward = QAction("Step Backward", menu)
        actBack = QAction("Send to Back (Bottom)", menu)
        actCopy = QAction("Copy", menu)
        actDelete = QAction("Delete", menu)

        total_boxes = len(self.canvas.boundingBoxes)
        idx = self.canvas.boundingBoxes.index(lClickedBox)

        if total_boxes <= 1 or len(self.canvas.selectedBoxes) == total_boxes:
            actSelect.setEnabled(False)
        if idx == total_boxes - 1:
            actFront.setEnabled(False)
            actStepForward.setEnabled(False)
        if idx == 0:
            actBack.setEnabled(False)
            actStepBackward.setEnabled(False)

        menu.addAction(actSelect)
        menu.addSeparator()
        menu.addAction(actFront)
        menu.addAction(actStepForward)
        menu.addAction(actStepBackward)
        menu.addAction(actBack)
        menu.addSeparator()
        menu.addAction(actCopy)
        menu.addAction(actDelete)

        action = menu.exec(self.canvas.mapToGlobal(pos))
        if not action:
            return

        if action == actSelect:
            self.canvas.setSelectedBoxes(list(self.canvas.boundingBoxes))

        elif action == actDelete:
            self._clipboardEngine.deleteSelected()

        elif action == actCopy:
            self._clipboardEngine.copySelected()

        elif action == actFront:
            self._mutationEngine.bringToFront(idx)

        elif action == actBack:
            self._mutationEngine.sendToBack(idx)

        elif action == actStepForward:
            self._mutationEngine.stepForward(idx)
            
        elif action == actStepBackward:
            self._mutationEngine.stepBackward(idx)

        self.canvas.update()
