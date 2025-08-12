import tkinter as tk
from tkinter import messagebox
from openpyxl import Workbook, load_workbook
import re # usado en emails
import os
#crear el libro de excel
nombre_archivo = 'datos.xlsx'

if os.path.exists(nombre_archivo):
    #comprobar si el archivo existe
    wk = load_workbook(nombre_archivo)
    ws = wk.active

else:
    #crear ek libro de excel
    wk = Workbook()
    ws = wk.active
    ws.append(["Nombre", "Edad", "Email", "Cargo", "Tiempo trabajando"])


# 
def guardar_datos():
    name = entry_name.get()
    age = entry_age.get()
    email = entry_email.get()
    charge = entry_charge.get()
    working_time = entry_working_time.get()
    datos_recogidos = [name, age, email, charge, working_time]
    
    if not name or not email or not charge or not working_time or not working_time: # si name, age, email esta EMPTY
        messagebox.showwarning(title='campos vacios',message='debes llenar todos los campos')
        print('datos recogidos: ',datos_recogidos)
        return

    #validar formato email
    if not re.match(r"[^@]+@+[^@]+\.[^@]+", email):
        messagebox.showwarning(title='advertencia',message='el correo electronico no es valido')
        return

    try:
        age = int(age)
    except ValueError:
        messagebox.showwarning(title='advertencia', message='a edad debe ser un numero ')
        return

    
    ws.append([name, age, email, charge, working_time])
    #wk.save(os.path.join('proyecto-uno/excel-creado/'), nombre_archivo)
    wk.save('proyecto-uno/excel-creado/'+ nombre_archivo)
    messagebox.showinfo(title='informacion', message='datos guardados con exito')

    entry_name.delete(0, tk.END)
    entry_age.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_working_time.delete(0, tk.END)

root = tk.Tk() # gets start
root.title("formulario del salvery")
root.configure(background='#4B6587')
label_style = {'background': "#4B6587", 'fg': 'white'} # diccionario
entry_style = {'background':'#D3D3D3', 'fg': 'black'} # diccionario

label_name = tk.Label(root, text='nombre', **label_style)
label_name.grid(row=0, column= 0, padx = 10, pady = 5)
label_age = tk.Label(root, text = 'Edad', **label_style)
label_age.grid(row=1, column = 0, padx = 10, pady = 5)
label_email = tk.Label(root, text='Email', **label_style)
label_email.grid(row=2, column = 0, padx= 10, pady=5)
label_charge = tk.Label(root, text = 'Cargo', **label_style)
label_charge.grid(row = 3,column = 0, padx = 10, pady = 5)
label_working_time = tk.Label(root, text = 'Tiempo en la empresa', **label_style)
label_working_time.grid(row = 4,column = 0, padx = 10, pady = 5)

entry_name = tk.Entry(root, **entry_style)
entry_name.grid(row=0, column= 1, padx = 10, pady = 5)
entry_age = tk.Entry(root, **entry_style)
entry_age.grid(row=1, column = 1, padx = 10, pady = 5)
entry_email = tk.Entry(root, **entry_style)
entry_email.grid(row=2, column = 1, padx= 10, pady=5)
entry_charge = tk.Entry(root, **entry_style)
entry_charge.grid(row = 3,column = 1, padx = 10, pady = 5)
entry_working_time = tk.Entry(root, **entry_style)
entry_working_time.grid(row = 4,column = 1, padx = 10, pady = 5)

button_save = tk.Button(root, text='guardar datos', command = guardar_datos,bg='#4B6587', fg='white')
button_save.grid(row=5, column = 0, padx= 5, pady = 10, columnspan= 2)


root.mainloop() # evita que se cierre una vez creado