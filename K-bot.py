#Import Modules
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap,QImage
from PyQt5.QtWidgets import QPushButton, QVBoxLayout,QHBoxLayout, QLabel, QWidget,QApplication
from random import choice
from PIL import Image
import sys

#Main App objects and settings
app= QApplication(sys.argv)
main_window=QWidget()
main_window.setWindowTitle("K-Bot")
main_window.resize(1000, 900)

#create all app objects
title= QLabel("Welcome Back!!!")
title.setStyleSheet("font-size: 27px; font-weight:bold;")
title.setAlignment(Qt.AlignCenter)
#using image module
image_path=r"C:\Users\Dell\OneDrive\Desktop\robot.jpg"
img= Image.open(image_path)

#Convert the PIL image to QPixmap
img=img.convert("RGBA")
data=img.tobytes("raw","RGBA")#Convert to bytes
q_image=QImage(data,img.width,img.height,QImage.Format_RGBA8888)#Create QImage
pixmap=QPixmap.fromImage(q_image)#Create Qpixmap

#Set the desired width and height for resizing
new_width=90
new_height=90

#Resize the QPixmap
pixmap=pixmap.scaled(new_width, new_height,Qt.KeepAspectRatio, Qt.SmoothTransformation)

#Design
master_layout=QVBoxLayout()
master_layout.setSpacing(0)#Set spacing to 5 pixels
master_layout.setContentsMargins(0,0,0,0)#No margins(left,top,right,bottom)

row1=QHBoxLayout()
row2=QHBoxLayout()

row1.addWidget(title, alignment=Qt.AlignCenter)

#Create a QLabel to display the image
image_label=QLabel()
image_label.setPixmap(pixmap)
row2.addWidget(image_label, alignment=Qt.AlignCenter)


master_layout.addLayout(row1)
master_layout.addLayout(row2)

main_window.setLayout(master_layout)
#image showing
# not necc now-img.show()

#Closing
main_window.show()
sys.exit(app.exec_())
