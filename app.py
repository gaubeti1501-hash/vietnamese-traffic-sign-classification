import tkinter as tk
from tkinter import filedialog
from tkinter import *
from PIL import ImageTk, Image, ImageOps
import numpy as np
from tkinter import messagebox
from keras.models import load_model

model = load_model('ml.keras')



classes = {
    1: 'Giới hạn tốc độ 30.',
    2: 'Giới hạn tốc độ 50.',
    3: 'Giới hạn tốc độ 60.',
    4: 'Giới hạn tốc độ 70.',
    5: 'Giới hạn tốc độ 80.',
    6: 'Biển cấm vượt.',
    7: 'Bắt đầu đường ưu tiên.',
    8: 'Dừng lại.',
    9: 'Cấm đi ngược chiều.',
    10: 'Hướng phải đi vòng chướng ngại vật.',
}

top = tk.Tk()
top.geometry('800x600')
top.title('Nhận diện biển báo giao thông')
top.configure(background='#F0F8FF')

label = Label(top, background='#F0F8FF', foreground='#00008B', font=('arial', 15, 'bold'))
sign_image = Label(top, borderwidth=2, relief="groove")

def classify(file_path):
    try:
        image = Image.open(file_path)
        image = ImageOps.grayscale(image)
        image = image.resize((32, 32))
        image = np.array(image)
        image = np.expand_dims(image, axis=0)
        if len(image.shape) == 3:
            image = np.expand_dims(image, axis=3)
        image = image.astype('float32')
        image /= 255
        pred = model.predict(image)
        sign = classes[np.argmax(pred) + 1]
        label.configure(foreground='black', text="Dự đoán phân loại biển: " + sign)
    except Exception as e:
        messagebox.showerror("Lỗi", f"Không thể phân loại ảnh: {e}")

def show_classify_button(file_path):
    classify_b = Button(top, text="Nhận diện", command=lambda: classify(file_path), padx=15, pady=5)


    classify_b.configure(background='#7FFFD4', foreground='black', font=('arial', 10, 'bold'))
    classify_b.place(relx=0.5, rely=0.9, anchor=CENTER)

def upload_image():
    try:
        file_path = filedialog.askopenfilename()
        uploaded = Image.open(file_path)
        uploaded.thumbnail((400, 400))
        im = ImageTk.PhotoImage(uploaded)

        sign_image.configure(image=im)
        sign_image.image = im
        label.configure(text='')
        show_classify_button(file_path)
    except:
        pass
    

upload = Button(top, text="Chọn Ảnh", command=upload_image, padx=15, pady=5)



upload.configure(background='#7FFFD4', foreground='black', font=('arial', 10, 'bold'))
upload.pack(side=BOTTOM, pady=20)

sign_image.pack(expand=True, pady=20)
label.pack(expand=True, pady=10)

heading = Label(top, text="Nhận diện biển báo giao thông", pady=20, font=('arial', 20, 'bold'))
heading.configure(background='#F0F8FF', foreground='#00008B')
heading.pack()

top.mainloop()