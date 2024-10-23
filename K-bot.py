#Import Modules
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap,QImage
from PyQt5.QtWidgets import QPushButton, QVBoxLayout,QHBoxLayout, QLabel, QWidget,QApplication,QFrame
from random import choice
from PIL import Image
import sys

#Main App objects and settings
app= QApplication(sys.argv)
main_window=QWidget()
main_window.setWindowTitle("K-Bot")
main_window.resize(1000, 900)
main_window.setStyleSheet("""
    QWidget {
        background-image: url("C:/Users/Dell/OneDrive/Desktop/pxfuel.jpg");
        background-repeat: no-repeat;
        background-position: center;
        background-size: cover;
        
    }
""")
   
#create all app objects
title= QLabel("Welcome Back!!!")
title.setStyleSheet("""
                    font-size: 35px; 
                    font-weight:bold; 
                    font-family:Monotype Corsiva;
                    background-color:transparent; 
                    color:black;
                    padding:10px
                    """)
text=QLabel("K-Bot") 
text.setStyleSheet("""
    font-size: 18px; 
    font-family: Comic Sans MS; 
    color: Green;
    background-color: transparent;
    padding: 5px;
""")
title.setAlignment(Qt.AlignCenter)
#using image module
image_path=r"C:\Users\Dell\OneDrive\Desktop\Robo.gif"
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
#master_layout.setSpacing(0)#Set spacing to 5 pixels
#master_layout.setContentsMargins(0,0,0,0)#No margins(left,top,right,bottom)

#Create horizontal layouts
#row1=QHBoxLayout()
#row1.setSpacing(10)
#row1.setAlignment(Qt)
#row2=QHBoxLayout()
#row2.setSpacing(0)

#Create a horizontal layout for title and image,aligned centrally
horizontal_layout=QHBoxLayout()
horizontal_layout.setSpacing(5)
horizontal_layout.setAlignment(Qt.AlignCenter)

#Create a horizontal line(QFrame)
H_line=QFrame()
H_line.setFrameShape(QFrame.HLine)
H_line.setFrameShadow(QFrame.Sunken)#Sunken shadow to give it depth
H_line.setStyleSheet("color: black;border-width:3px;border-style:solid;")

#Create two vertical lines
"""V_line1=QFrame()
V_line1.setFrameShape(QFrame.VLine)
V_line1.setFrameShadow(QFrame.Sunken)
V_line1.setStyleSheet("color: black;border-width:3px;border-style:solid;")
V_line1.setLayoutDirection(direction=AlignLeft)

V_line2=QFrame()
V_line2.setFrameShape(QFrame.VLine)
V_line2.setFrameShadow(QFrame.Sunken)
V_line2.setStyleSheet("color: black;border-width:3px;border-style:solid;")
V_line2.setLayoutDirection(direction=Align.Right)"""

#Create a QLabel to display the image
image_label=QLabel()
image_label.setPixmap(pixmap)
image_label.setStyleSheet("""
                          background-color: transparent;
                          padding:5px;
                          """)
#row2.addWidget(image_label, alignment=Qt.AlignCenter)

#master_layout.addLayout(row1)
#master_layout.addLayout(row2)

#Add the title and image next to  each other
horizontal_layout.addWidget(text)
horizontal_layout.addWidget(image_label)



#Adding to master layout
master_layout.addLayout(horizontal_layout)
master_layout.setAlignment(Qt.AlignTop)

#Add the text below the horizontal layout
master_layout.addWidget(title)
master_layout.addWidget(H_line)
"""master_layout.addWidget(V_line1)
master_layout.addWidget(V_line2)"""
main_window.setLayout(master_layout)
#image showing
# not necc now-img.show()

#Closing
main_window.show()
sys.exit(app.exec_())
