import tkinter as tk

root = tk.Tk()
root.title("Login")
root.geometry("300x250")

tk.Label(root, text="Email").pack()
tk.Label(root, text="Senha").pack()

email_entry = tk.Entry(root)
email_entry.pack()

senha_entry = tk.Entry(root, show="*")
senha_entry.pack()

resultado = tk.Label(root, text="")
resultado.pack()

def enviar():
    email = email_entry.get()
    senha = senha_entry.get()
    resultado.config(text=f"Email: {email}\nSenha: {senha}")

tk.Button(root, text="Enviar", command=enviar).pack()

root.mainloop()
