import os
import sys
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5 import QtGui
from PyQt5 import uic
import cv2

class Mainwindow(QMainWindow):
    def setupUi(self, Mainwindow):
        self.setWindowIcon(QtGui.QIcon(('img.jpg')))
    
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        uic.loadUi("robotWorldUI.ui", self)
        self.setWindowTitle("Test UI")
        
        # Explicitly connect getYourRobot button to sLoad method
        self.getYourRobot.clicked.connect(self.sLoad)
        
        self.show()
    
    def sLoad(self):
        self.segimg = cv2.imread("image.png", -1)
        # cv2.imshow("test", self.segimg)
        # cv2.waitKey(0)
        
        cv2.cvtColor(self.segimg, cv2.COLOR_RGB2BGR, self.segimg)
        qimg = QImage(self.segimg, self.segimg.shape[1], self.segimg.shape[0], QImage.Format_RGB888)
        pix = QPixmap.fromImage(qimg)
        self.robotInfoLabel.setScaledContents(True)
        self.robotInfoLabel.setPixmap(pix)

if __name__ == '__main__':
    app = QApplication([])
    ex = Mainwindow()
    sys.exit(app.exec_())