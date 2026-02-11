import customtkinter as ctk

# Configuração aparência
ctk.set_appearance_mode('dark')

# Criação das funções de funcionalidades
def validar_login():
    usuario = campo_usuario.get()
    senha = campo_senha.get()
    confirmacao = campo_confirmacao.get()

    # Verificar usuário e senha
    if usuario == 'Caio Silva' and senha == '123456' and confirmacao == '123456':
        resultado_login.configure(text='Login feito com sucesso!', text_color='green')
    else:
        resultado_login.configure(text='Login incorreto', text_color='red')

# Criação da janela principal
app = ctk.CTk()
app.title('Sistema de Login')
app.geometry('400x400')

# Label e Entry do Usuário
label_usuario = ctk.CTkLabel(app, text='Usuário:')
label_usuario.pack(pady=5)
campo_usuario = ctk.CTkEntry(app, placeholder_text='Digite seu usuário')
campo_usuario.pack(pady=5)

# Label e Entry da Senha
label_senha = ctk.CTkLabel(app, text='Senha:')
label_senha.pack(pady=5)
campo_senha = ctk.CTkEntry(app, placeholder_text='Digite sua senha', show='*')
campo_senha.pack(pady=5)

# Label e Entry da Confirmação de Senha
label_confirmacao = ctk.CTkLabel(app, text='Confirme sua senha:')
label_confirmacao.pack(pady=5)
campo_confirmacao = ctk.CTkEntry(app, placeholder_text='Confirme a sua senha', show='*')
campo_confirmacao.pack(pady=5)

# Botão de Login
botao_login = ctk.CTkButton(app, text='Login', command=validar_login)
botao_login.pack(pady=5)

# Campo de feedback
resultado_login = ctk.CTkLabel(app, text='')
resultado_login.pack(pady=10)

# Iniciar a aplicação
app.mainloop()
