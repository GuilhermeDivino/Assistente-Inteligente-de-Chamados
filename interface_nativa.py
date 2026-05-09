import tkinter as tk
from tkinter import messagebox
import pickle

class AppChamados:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Chamados TI")
        self.root.geometry("450x550")

        # 1. Carrega os modelos treinados [cite: 2, 28]
        try:
            with open('modelo_chamados.pkl', 'rb') as arquivo:
                self.modelos = pickle.load(arquivo)
            self.ia_categoria = self.modelos['categoria']
            self.ia_prioridade = self.modelos['prioridade']
        except Exception as e:
            messagebox.showerror("Erro", f"Não foi possível carregar o modelo: {e}")

        # --- Layout da Interface ---
        tk.Label(root, text="Abertura de Chamado", font=("Arial", 16, "bold")).pack(pady=10)

        tk.Label(root, text="Nome do Solicitante:").pack()
        self.ent_nome = tk.Entry(root, width=40)
        self.ent_nome.pack(pady=5)

        tk.Label(root, text="Setor:").pack()
        self.ent_setor = tk.Entry(root, width=40)
        self.ent_setor.pack(pady=5)

        tk.Label(root, text="Descreva o problema:").pack()
        self.txt_desc = tk.Text(root, width=40, height=8)
        self.txt_desc.pack(pady=5)

        self.btn_enviar = tk.Button(root, text="Enviar Chamado", command=self.processar, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
        self.btn_enviar.pack(pady=20)

        # Painel de Resultado
        self.lbl_res = tk.Label(root, text="", justify="left", font=("Arial", 10))
        self.lbl_res.pack(pady=10)

    def processar(self):
        descricao = self.txt_desc.get("1.0", "end-1c").strip()
        
        if not descricao:
            messagebox.showwarning("Aviso", "Por favor, descreva o problema!")
            return

        # 2. IA faz a triagem baseada nos dados treinados [cite: 1, 2, 28]
        categoria = self.ia_categoria.predict([descricao])[0]
        prioridade = self.ia_prioridade.predict([descricao])[0]

        # 3. Lógica de tempo de resposta do chatbot original [cite: 21]
        tempo = "24 horas"
        if prioridade == "Alta":
            tempo = "1 hora (URGENTE)"
        elif prioridade == "Media":
            tempo = "4 horas"

        # Exibe o resultado na tela
        resultado = (
            f"CHAMADO PROCESSADO:\n"
            f"---------------------------\n"
            f"Categoria: {categoria}\n"
            f"Prioridade: {prioridade}\n"
            f"Previsão: {tempo}"
        )
        self.lbl_res.config(text=resultado)
        messagebox.showinfo("Sucesso", "Chamado classificado com sucesso!")

if __name__ == "__main__":
    janela = tk.Tk()
    app = AppChamados(janela)
    janela.mainloop()