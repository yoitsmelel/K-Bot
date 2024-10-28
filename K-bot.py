#Import Modules
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap,QImage
from PyQt5.QtWidgets import QPushButton,QLineEdit, QVBoxLayout,QHBoxLayout, QLabel, QWidget,QApplication,QFrame,QLineEdit, QTextBrowser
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
 
# Input for name
input_field=QLineEdit()
input_field.setPlaceholderText("Enter your name")
input_field.setStyleSheet("font-size: 16px;")

response_browser=QTextBrowser()
response_browser.setStyleSheet("font-size: 18px;")
response_browser.setAlignment(Qt.AlignBottom)

# Variable to track state
state= 'name' # Can be "name" or "feeling"

#Function to handle input
def handle_input():
    global state 
    user_input=input_field.text()

    if state=="name":
        response_browser.append(f"<b>Hello, {user_input}!</b> How are you feeling today?")
        input_field.setPlaceholderText("Enter how you're feeling")
        input_field.clear() # Clear the input field
        state="feeling" #Change state to expecting feeling input
    elif state=="feeling":
        response_browser.append(f"I'm glad to hear you're feeling <b> {user_input} </b>")
        input_field.setPlaceholderText("Enter your name") #Reset to name input
        input_field.clear()
        state="name"
#Connect Enter key to show_greeting function
input_field.returnPressed.connect(handle_input)

#Design
master_layout=QVBoxLayout()
content_layout=QVBoxLayout()

#Create a horizontal layout for title and image,aligned centrally
horizontal_layout=QHBoxLayout()
horizontal_layout.setSpacing(5)
horizontal_layout.setAlignment(Qt.AlignCenter)

#Create a horizontal line(QFrame)
H_line=QFrame()
H_line.setFrameShape(QFrame.HLine)
H_line.setFrameShadow(QFrame.Sunken)#Sunken shadow to give it depth
H_line.setStyleSheet("color: black;border-width:3px;border-style:solid;")

#Create a QLabel to display the image
image_label=QLabel()
image_label.setPixmap(pixmap)
image_label.setStyleSheet("""
                          background-color: transparent;
                          padding:5px;
                          """)

#Add the title and image next to  each other
horizontal_layout.addWidget(text)
horizontal_layout.addWidget(image_label)
content_layout.addWidget(response_browser)
content_layout.addWidget(input_field)




#Adding to master layout
master_layout.addLayout(horizontal_layout)
master_layout.setAlignment(Qt.AlignTop)



#Add the text below the horizontal layout
master_layout.addWidget(title)
master_layout.addWidget(H_line)
master_layout.addLayout(content_layout)



main_window.setLayout(master_layout)

#Closing
main_window.show()
sys.exit(app.exec_())
