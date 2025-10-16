import tkinter as tk
import sqlite3


root =tk.Tk()
root.title('INTEGRATION')
root.geometry('300x350')

lable_id =tk.Label(root,text='Student ID')
lable_id.pack(pady=(15,5))
entry_id = tk.Entry(root,width=25)
entry_id.pack()

lable_name =tk.Label(root,text='Student Name')
lable_name.pack(pady=(10,5))
entry_name = tk.Entry(root,width=25)
entry_name.pack()

def print_student(gi):
    student_id = entry_id.get()
    student_name = entry_name.get()

    print('Student ID :{}',format(student_id))
    print('student Name :{}',format(student_name))
    print('-'*30)

botton_print =tk.Button(root,text='Print',command=print_student)
botton_print.pack(pady=15)

conn =sqlite3.connect('Student.db')
curor =conn.cursor()

def create_student():
    student_id =entry_id.get()
    student_name =entry_name.get().lower()

    curor.execute('INSERT INTO DB_student(db_student_id,db_student_name)VALUES(?,?)',(student_id,student_name))
    conn.commit()

    print('Student ID: {}'.format(student_id))
    print('student_name: {}'.format(student_name))
    print('-'*30)

botton_create =tk.Button(root, text='Create',command=create_student)
botton_create.pack(pady=20)

def overview_student():
    curor.execute('SELECT * from DB_student')
    overview= curor.fetchall()
    print (overview)



botton_overview=tk.Button(root, text='Overview',command=overview_student)
botton_overview.pack(pady=25)
    

print("hello world")

root.mainloop()