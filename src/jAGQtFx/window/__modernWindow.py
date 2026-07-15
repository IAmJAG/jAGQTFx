# ==================================================================================
from PySide6.QtCore import QSettings

# ==================================================================================
from .windowBase import MainWindow


# ==================================================================================
class modernWindow(MainWindow):
    def __init__(self, name: str = None) -> None:
        super().__init__(name, False)

    def initializeSettings(self) -> None:
        company = self.Company if hasattr(self, "Company") else "jAGQtFx" 
        applicationId = self.ApplicationId if hasattr(self, "ApplicationId") else "jAGQtFx::MainWindow"
        self._qsettings = QSettings(company, applicationId)

    def saveWindowState(self) -> None:
        self.Settings.setValue("geometry", self.geometry())
        self.Settings.setValue("windowState", self.windowState())

    def restoreWindowsState(self) -> None:
        if self.InvokeRequired:
            return self.invoke()
        if self.Settings.contains("geometry"):
            self.setGeometry(self.Settings.value("geometry"))

        if self.Settings.contains("windowState"):
            self.setWindowState(self.Settings.value("windowState"))

    @property
    def Settings(self) -> QSettings:
        return self._qsettings

    @Settings.setter
    def Settings(self, value: QSettings):
        self._qsettings = value