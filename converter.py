import tkinter as tk
from tkinter import filedialog
import img2pdf

def conversion(file_path):
    with open("name.pdf","wb") as f1:
	    f1.write(img2pdf.convert(file_path))
def open_file():
    file_path = filedialog.askopenfilename(initialdir = "/",
    title = "select a file",
    filetypes = (("Images","*png"),("all files", "*.*")))
    if file_path:
        try:
            with open(file_path,'rb') as file:
                conversion(file_path)
        except Exception as e:
            print(e)

root = tk.Tk()
root.title("pdf")
button = tk.Button(root,text="Select file",command = open_file)
button.pack(pady=8)


root.mainloop()