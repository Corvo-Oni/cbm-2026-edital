
from tkinter import messagebox, ttk, simpledialog
from PIL import Image
import json
import os
import customtkinter as ctk

# --- CONFIGURAÇÃO DE CORES ---
ctk.set_appearance_mode("dark")
COR_FUNDO = "#1e1e2f"
COR_CARD = "#2a2a40"
COR_BOTAO_RED = "#860f19"
COR_DESTAQUE = "#ff9f1c"

ARQUIVO_DADOS = "inscricoes_bombeiros_edital_2026.json"
NOME_IMAGEM_BRASAO = "bombeiros_sf.png"
# Usar caminho absoluto para garantir que encontra a imagem
CAMINHO_IMAGEM = os.path.join(os.path.dirname(os.path.abspath(__file__)), NOME_IMAGEM_BRASAO) 

# --- FUNÇÕES DE DADOS ---
def criar_validador_max_chars(var, max_chars=255):
    """Cria um callback para limitar o texto de um StringVar a um número máximo de caracteres"""
    def callback(*args):
        if len(var.get()) > max_chars:
            var.set(var.get()[:max_chars])
    return callback

def salvar_dados(dados):
    try:
        with open(ARQUIVO_DADOS, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao salvar: {e}")
        return False

def carregar_dados():
    if os.path.exists(ARQUIVO_DADOS):
        try:
            with open(ARQUIVO_DADOS, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return []
    return []

# --- INTERFACE PRINCIPAL ---
class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("CBM 2026 - Edital de Inscrição")
        self.geometry("900x850")
        self.configure(fg_color=COR_FUNDO)

        # Variáveis de controle para limitação de caracteres
        self.var_nome = ctk.StringVar()
        self.var_idade = ctk.StringVar()
        self.var_discord = ctk.StringVar()
        self.var_motivo = ctk.StringVar()
        
        # Configurar validação de 255 caracteres
        self.var_nome.trace_add("write", criar_validador_max_chars(self.var_nome))
        self.var_idade.trace_add("write", criar_validador_max_chars(self.var_idade))
        self.var_discord.trace_add("write", criar_validador_max_chars(self.var_discord))
        self.var_motivo.trace_add("write", criar_validador_max_chars(self.var_motivo))

        # Conteiner Principal (Card)
        self.card = ctk.CTkFrame(self, fg_color=COR_CARD, corner_radius=15)
        self.card.pack(pady=40, padx=40, fill="both", expand=True)

        # Botão discreto para Admin no topo
        self.btn_admin = ctk.CTkButton(self.card, text="⚙️ ACESSO RESTRITO", width=100, height=20,
                                       fg_color="transparent", text_color="#555577", 
                                       hover_color="#33334d", command=self.solicitar_senha_admin)
        self.btn_admin.pack(pady=(10, 0), anchor="e", padx=10)

        # Brasão
        try:
            if os.path.exists(CAMINHO_IMAGEM):
                img = Image.open(CAMINHO_IMAGEM)
                # Converter para RGBA para melhor compatibilidade
                if img.mode != 'RGBA':
                    img = img.convert('RGBA')
                self.img_pil = img  # Manter referência para evitar garbage collection
                self.img_brasao = ctk.CTkImage(light_image=self.img_pil, dark_image=self.img_pil, size=(200, 200))
                img_label = ctk.CTkLabel(self.card, image=self.img_brasao, text="")
                img_label.pack(pady=10)
                print(f"Imagem carregada: {CAMINHO_IMAGEM}")
            else:
                print(f"Arquivo não encontrado: {CAMINHO_IMAGEM}")
                ctk.CTkLabel(self.card, text="[BRASÃO CBM]", text_color=COR_DESTAQUE).pack(pady=10)
        except Exception as e:
            print(f"Erro ao carregar imagem: {e}")
            import traceback
            traceback.print_exc()
            ctk.CTkLabel(self.card, text="[BRASÃO CBM]", text_color=COR_DESTAQUE).pack(pady=10)

        ctk.CTkLabel(self.card, text="INSCRIÇÃO EDITAL CBM 2026", font=("Roboto", 18, "bold"), text_color=COR_DESTAQUE).pack()
        ctk.CTkLabel(self.card, text="Preencha os campos abaixo", font=("Roboto", 11), text_color="#a0a0b0").pack(pady=(0, 20))

        # Linha 1: Nome e Idade lado a lado
        frame1 = ctk.CTkFrame(self.card, fg_color="transparent")
        frame1.pack(fill="x", padx=30, pady=5)
        
        frame1_left = ctk.CTkFrame(frame1, fg_color="transparent")
        frame1_left.pack(side="left", fill="both", expand=True, padx=(0, 5))
        ctk.CTkLabel(frame1_left, text="Nome na Cidade *", font=("Roboto", 13, "bold")).pack(anchor="w", pady=(0, 5))
        self.nome = ctk.CTkEntry(frame1_left, placeholder_text="Digite seu nome", height=35, fg_color="#3b3b54", border_width=1, textvariable=self.var_nome)
        self.nome.pack(fill="x")
        
        frame1_right = ctk.CTkFrame(frame1, fg_color="transparent")
        frame1_right.pack(side="right", fill="both", expand=False, padx=(5, 0), ipadx=60)
        ctk.CTkLabel(frame1_right, text="Idade *", font=("Roboto", 13, "bold")).pack(anchor="w", pady=(0, 5))
        self.idade = ctk.CTkEntry(frame1_right, placeholder_text="Ex: 25", height=35, fg_color="#3b3b54", border_width=1, textvariable=self.var_idade)
        self.idade.pack(fill="x")

        # Disponibilidade
        ctk.CTkLabel(self.card, text="Disponibilidade *", font=("Roboto", 13, "bold")).pack(anchor="w", padx=30, pady=(15, 5))
        self.check_vars = {t: ctk.BooleanVar() for t in ["Manhã", "Tarde", "Noite", "Madrugada"]}
        frame_check = ctk.CTkFrame(self.card, fg_color="transparent")
        frame_check.pack(anchor="w", padx=30, pady=2)
        for i, (texto, var) in enumerate(self.check_vars.items()):
            if i % 2 == 0:
                frame_row = ctk.CTkFrame(frame_check, fg_color="transparent")
                frame_row.pack(fill="x")
            ctk.CTkCheckBox(frame_row, text=texto, variable=var).pack(side="left", padx=10)

        # Linha 2: Discord e Trabalhou Bombeiros lado a lado
        frame2 = ctk.CTkFrame(self.card, fg_color="transparent")
        frame2.pack(fill="x", padx=30, pady=5)
        
        frame2_left = ctk.CTkFrame(frame2, fg_color="transparent")
        frame2_left.pack(side="left", fill="both", expand=True, padx=(0, 5))
        ctk.CTkLabel(frame2_left, text="ID do Discord *", font=("Roboto", 13, "bold")).pack(anchor="w", pady=(10, 5))
        self.discord = ctk.CTkEntry(frame2_left, placeholder_text="Ex: usuario#1234", height=35, fg_color="#3b3b54", border_width=1, textvariable=self.var_discord)
        self.discord.pack(fill="x")
        
        frame2_right = ctk.CTkFrame(frame2, fg_color="transparent")
        frame2_right.pack(side="right", fill="both", expand=False, padx=(5, 0), ipadx=40)
        ctk.CTkLabel(frame2_right, text="Já trabalhou nos bombeiros? *", font=("Roboto", 13, "bold")).pack(anchor="w", pady=(10, 5))
        self.trabalhou_bombeiros = ctk.CTkComboBox(frame2_right, values=["Selecione...", "Sim", "Não"], height=35, fg_color="#3b3b54", border_width=1, state="readonly")
        self.trabalhou_bombeiros.pack(fill="x")
        self.trabalhou_bombeiros.set("Selecione...")

        # Motivo (campo grande)
        self.motivo = self.criar_campo("Por qual motivo você gostaria de trabalhar conosco? *", "Digite sua motivação", self.var_motivo)
        
        # Botão Salvar
        self.btn_confirmar = ctk.CTkButton(self.card, text="CONFIRMAR INSCRIÇÃO", fg_color=COR_BOTAO_RED,
                                          font=("Roboto", 14, "bold"), height=45, command=self.confirmar_inscricao)
        self.btn_confirmar.pack(pady=30, padx=30, fill="x")

    def criar_campo(self, label, placeholder, var=None):
        ctk.CTkLabel(self.card, text=label, font=("Roboto", 13, "bold")).pack(anchor="w", padx=30, pady=(10, 0))
        entry = ctk.CTkEntry(self.card, placeholder_text=placeholder, height=35, fg_color="#3b3b54", border_width=1, textvariable=var)
        entry.pack(fill="x", padx=30, pady=5)
        return entry

    def confirmar_inscricao(self):
        turnos = [t for t, v in self.check_vars.items() if v.get()]
        if not self.nome.get() or not self.idade.get() or not self.discord.get() or not turnos or self.trabalhou_bombeiros.get() == "Selecione..." or not self.motivo.get():
            messagebox.showwarning("Aviso", "Preencha todos os campos obrigatórios!")
            return
        
        dados = carregar_dados()
        dados.append({"nome": self.nome.get(), "idade": self.idade.get(), "discord": self.discord.get(), "turnos": ", ".join(turnos), "trabalhou_bombeiros": self.trabalhou_bombeiros.get(), "motivo": self.motivo.get()})
        if salvar_dados(dados):
            messagebox.showinfo("Sucesso", "Inscrição enviada ao comando!")
            self.limpar()

    def limpar(self):
        self.nome.delete(0, 'end'); self.idade.delete(0, 'end'); self.discord.delete(0, 'end'); self.motivo.delete(0, 'end')
        self.trabalhou_bombeiros.set("Selecione...")
        for v in self.check_vars.values(): v.set(False)

    # --- LÓGICA DO ADMINISTRADOR ---
    def solicitar_senha_admin(self):
        senha = simpledialog.askstring("Acesso Restrito", "Digite a senha do Comando:", show="*")
        if senha == "bombeirosCDB2026":
            self.abrir_tela_admin()
        elif senha is not None:
            messagebox.showerror("Erro", "Senha incorreta! Acesso negado.")

    def abrir_tela_admin(self):
        janela_adm = ctk.CTkToplevel(self)
        janela_adm.title("PAINEL DE CONTROLE - EDITAL 2026")
        janela_adm.geometry("800x500")
        janela_adm.configure(fg_color=COR_FUNDO)
        janela_adm.grab_set() # Foca apenas nesta janela

        ctk.CTkLabel(janela_adm, text="RELATÓRIO DE INSCRITOS", font=("Roboto", 20, "bold"), text_color=COR_DESTAQUE).pack(pady=20)

        # Tabela (Treeview) - Usamos o estilo do Tkinter dentro do CustomTkinter
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background=COR_CARD, foreground="white", fieldbackground=COR_CARD, borderwidth=0)
        style.map("Treeview", background=[('selected', COR_BOTAO_RED)])

        colunas = ("nome", "idade", "discord", "turnos", "trabalhou_bombeiros", "motivo")
        tree = ttk.Treeview(janela_adm, columns=colunas, show="headings")
        tree.heading("nome", text="Nome")
        tree.heading("idade", text="Idade")
        tree.heading("discord", text="Discord")
        tree.heading("turnos", text="Turnos")
        tree.heading("trabalhou_bombeiros", text="Trabalhou Antes?")
        tree.heading("motivo", text="Motivação")
        
        # Ajuste de largura das colunas
        tree.column("nome", width=140); tree.column("idade", width=50); tree.column("discord", width=120); tree.column("turnos", width=150); tree.column("trabalhou_bombeiros", width=100); tree.column("motivo", width=200)
        
        tree.pack(fill="both", expand=True, padx=20, pady=10)

        # Carregar dados na tabela
        dados = carregar_dados()
        for p in dados:
            tree.insert("", "end", values=(p["nome"], p["idade"], p["discord"], p["turnos"], p.get("trabalhou_bombeiros", "N/A"), p.get("motivo", "N/A")))

        ctk.CTkButton(janela_adm, text="FECHAR PAINEL", fg_color=COR_BOTAO_RED, command=janela_adm.destroy).pack(pady=20)

if __name__ == "__main__":
    app = App()
    app.mainloop()