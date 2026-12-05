import tkinter as tk

def calculate_premium():

    sum_assured = float(entry.get())
    premium = sum_assured * 0.05
    result_label.config(text=f"Illustrative Premium: ₹{premium:.2f}") #it keeps 2 decimal places. =2f


window = tk.Tk()  #tk.Label()
                  #tk.Button()

window.title("TFLInsurance Premium Calculator")
window.geometry("400x250")#geometry is a Tkinter method used to set the size of the window.

label = tk.Label(window, text="Enter Sum Assured")
label.pack(pady=10)#pack means place the widget(button or lable) inside the window.

entry = tk.Entry(window)#We use tk.Entry to create an input box,
entry.pack()

button = tk.Button( window, text="Calculate Premium", command=calculate_premium)

button.pack(pady=20)
result_label = tk.Label(window, text="")
result_label.pack()

window.mainloop()#window सतत सुरू ठेव