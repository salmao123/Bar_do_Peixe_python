from tkinter import *

class Lanche():
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def __str__(self):
        return self.nome

class Usuario():
    def __init__(self, nome, email, senha, saldo, adm):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.saldo = saldo
        self.adm = adm
        self.pedidos = []

    def __str__(self):
        return self.nome

class Pedido():                         # descobrir o que fazer aqui
    def __init__(self):
        self.lanches = []
        self.pagamento = 0

    def __str__(self):
        return 'tem um pedido aqui'

class Banco():
    def __init__(self):
        self.usuarios = []
        self.lanches = []
        self.pedidos = []

    def get_usuarios(self):
            if not self.usuarios:
                print("Nenhum usuário encontrado")
            else:
                for u in self.usuarios:
                    print(u)

    def get_lanches(self):
            if not self.lanches:
                print("Nenhum lanche encontrado")
            else:
                for l in self.lanches:
                    print(l)
    
    def get_pedidos(self):
        if not self.pedidos:
            print("Nenhum pedido encontrado")
        else:
            for p in self.pedidos:
                print(p)

class Main():
    def __init__(self):
        self.banco = Banco()
        self.window = Tk()
        self.tela = []

    def criar_conta(self):
        print("Você criou uma conta")

    def entrar_conta(self):
        print("Você entrou na sua conta")

    def limpar_tela(self):
        if self.tela:
            for item in reversed(self.tela):
                item.destroy()
                self.tela.remove(item)

        return

    def adm(self):
        self.limpar_tela()
        titulo = Label(
                    self.window,
                    text= "Login",
                    font=(('Arial', 40, 'bold')),
                    fg="#ebe83a",
                    bg="#770909"
                )
        
        titulo.pack()
        self.tela.append(titulo)

        get_usuarios_label = Button(
                            self.window,
                            text= "Usuários",
                            relief=RAISED,
                            bd=5,
                            padx=10,
                            pady=10,
                            command=self.banco.get_usuarios
                            )

        get_usuarios_label.place(x=225, y=100)
        self.tela.append(get_usuarios_label)

        get_lanches_label = Button(
                            self.window,
                            text= "Lanches",
                            relief=RAISED,
                            bd=5,
                            padx=10,
                            pady=10,
                            command=self.banco.get_lanches
                            )

        get_lanches_label.place(x=415, y=100)
        self.tela.append(get_lanches_label)

        get_pedidos_label = Button(
                                self.window,
                                text= "Pedidos",
                                relief=RAISED,
                                bd=5,
                                padx=10,
                                pady=10,
                                command=self.banco.get_pedidos
                                )
    
        get_pedidos_label.place(x=318, y=160)
        self.tela.append(get_pedidos_label)

        botao_voltar = Button(
            self.window,
            text="↩",
            font=("Arial", 20),
            fg="#ebe83a",
            bg="#770909",
            command=self.login
        )
        
        botao_voltar.place(x=0, y=0)
        self.tela.append(botao_voltar)

    def cardapio(self):
        self.limpar_tela()
        titulo = Label(
            self.window,
            text="Cardapio",
            font=("Comic Sans", 30, "bold"),
            fg="#ebe83a",
            bg="#770909"
        )

        titulo.pack()
        self.tela.append(titulo)

        botao_voltar = Button(
            self.window,
            text="↩",
            font=("Arial", 20),
            fg="#ebe83a",
            bg="#770909",
            command=self.login
        )

        botao_voltar.place(x=0, y=0)
        self.tela.append(botao_voltar)

    def login(self):
        self.limpar_tela()
        titulo = Label(
            self.window,
            text="Login",
            font=("Arial", 40),
            fg="#ebe83a",
            bg="#770909"
        )

        titulo.pack()
        self.tela.append(titulo)

        botao_normal = Button(
            self.window,
            text="Botão normal",
            command=self.cardapio,
            fg="#ebe83a",
            bg="#770909"
        )

        botao_normal.place(x=317, y=80)
        self.tela.append(botao_normal)

        botao_especial = Button(
            self.window,
            text="Botão especial",
            command=self.adm,
            fg="#ebe83a",
            bg="#770909"
        )

        botao_especial.place(x=316, y= 110)
        self.tela.append(botao_especial)

    def main(self):

        self.window.title("Tela")
        self.window.geometry("720x560")
        self.window.config(background="#e6d059")

        self.login()

        self.window.mainloop()

if __name__ == "__main__":

    main = Main()
    main.main()