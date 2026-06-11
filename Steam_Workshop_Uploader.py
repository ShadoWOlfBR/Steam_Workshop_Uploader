import customtkinter as ctk
from tkinter import filedialog
import subprocess
import threading
import tempfile
import os
import json  # Importado para lidar com o arquivo de configuração

LANGUAGES = {
    "Português": {
        "title": "Steam Workshop Uploader",
        "steamcmd": "SteamCMD",
        "steam_user": "Usuário Steam",
        "mod_title": "Título",
        "description": "Descrição",
        "changelog": "Changelog",
        "paks_folder": "Pasta PAKS",
        "preview_image": "Imagem Preview",
        "visibility": "Visibilidade",
        "public": "Público",
        "friends": "Amigos",
        "hidden": "Oculto",
        "publish": "Publicar Mod",
        "language": "Idioma"
    },

    "English": {
        "title": "Steam Workshop Uploader",
        "steamcmd": "SteamCMD",
        "steam_user": "Steam User",
        "mod_title": "Title",
        "description": "Description",
        "changelog": "Changelog",
        "paks_folder": "PAKS Folder",
        "preview_image": "Preview Image",
        "visibility": "Visibility",
        "public": "Public",
        "friends": "Friends Only",
        "hidden": "Hidden",
        "publish": "Upload Mod",
        "language": "Language"
    },
    "Español": {
        "title": "Herramienta para subir Mods a Steam Workshop",
        "steamcmd": "SteamCMD",
        "steam_user": "Usuario de Steam",
        "mod_title": "Título",
        "description": "Descripción",
        "changelog": "Historial de cambios",
        "paks_folder": "Carpeta PAKS",
        "preview_image": "Imagen de vista previa",
        "visibility": "Visibilidad",
        "public": "Público",
        "friends": "Amigos",
        "hidden": "Oculto",
        "publish": "Publicar mod",
        "language": "Idioma"
    }
}

APPID = "2254890"
CONFIG_FILE = "config.json"  # Nome do arquivo onde o idioma será salvo

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class WorkshopUploader(ctk.CTk):

    def __init__(self):
        super().__init__()

        # Carrega o idioma salvo ou define o padrão ("Português")
        self.idioma_atual = self.carregar_configuracao()
        self.lang = LANGUAGES[self.idioma_atual]

        self.title(self.lang["title"])
        self.geometry("900x750")

        self.criar_interface()

    def carregar_configuracao(self):
        """Tenta ler o arquivo de configuração. Retorna o idioma salvo ou o padrão."""
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                    dados = json.load(f)
                    idioma = dados.get("language", "Português")
                    # Verifica se o idioma carregado é válido no dicionário
                    if idioma in LANGUAGES:
                        return idioma
            except Exception:
                pass
        return "Português"

    def salvar_configuracao(self, idioma):
        """Salva o idioma selecionado no arquivo de configuração."""
        try:
            with open(CONFIG_FILE, "w", encoding="utf-8") as f:
                json.dump({"language": idioma}, f, ensure_ascii=False, indent=4)
        except Exception as e:
            print(f"Erro ao salvar configuração: {e}")

    def criar_interface(self):

        # Configura as colunas
        self.grid_columnconfigure(1, weight=1)
        
        # Garante o comportamento das linhas do grid
        for i in range(10):
            self.grid_rowconfigure(i, weight=0)
        self.grid_rowconfigure(10, weight=1)

        row = 0

        # --- SELETOR DE IDIOMA NO TOPO (Row 0) ---
        self.lbl_language = ctk.CTkLabel(
            self,
            text=self.lang["language"]
        )
        self.lbl_language.grid(
            row=row,
            column=0,
            padx=10,
            pady=5,
            sticky="w"
        )

        self.language_menu = ctk.CTkOptionMenu(
            self,
            values=["Português", "English", "Español"],
            command=self.mudar_idioma
        )
        # Define o menu de opções visualmente com o idioma carregado
        self.language_menu.set(self.idioma_atual)
        self.language_menu.grid(
            row=row,
            column=1,
            padx=10,
            pady=5,
            sticky="w"
        )

        row += 1

        # --- COMPONENTES DO FORMULÁRIO ---
        self.lbl_steamcmd = ctk.CTkLabel(
            self,
            text=self.lang["steamcmd"]
        )
        self.lbl_steamcmd.grid(
            row=row, column=0, padx=10, pady=5, sticky="w"
        )

        self.steamcmd = ctk.CTkEntry(self)
        self.steamcmd.grid(
            row=row, column=1, padx=10, pady=5, sticky="ew"
        )

        ctk.CTkButton(
            self,
            text="...",
            width=40,
            command=self.selecionar_steamcmd
        ).grid(row=row, column=2, padx=10, pady=5)

        row += 1

        self.lbl_usuario = ctk.CTkLabel(
            self,
            text=self.lang["steam_user"]
        )
        self.lbl_usuario.grid(
            row=row, column=0, padx=10, pady=5, sticky="w"
        )

        self.usuario = ctk.CTkEntry(self)
        self.usuario.grid(
            row=row, column=1, padx=10, pady=5, sticky="ew"
        )

        row += 1

        self.lbl_titulo = ctk.CTkLabel(
            self,
            text=self.lang["mod_title"]
        )
        self.lbl_titulo.grid(
            row=row, column=0, padx=10, pady=5, sticky="w"
        )

        self.titulo = ctk.CTkEntry(self)
        self.titulo.grid(
            row=row, column=1, padx=10, pady=5, sticky="ew"
        )

        row += 1

        self.lbl_descricao = ctk.CTkLabel(
            self,
            text=self.lang["description"]
        )
        self.lbl_descricao.grid(
            row=row, column=0, padx=10, pady=5, sticky="nw"
        )

        self.descricao = ctk.CTkTextbox(self, height=120)
        self.descricao.grid(
            row=row, column=1, padx=10, pady=5, sticky="ew"
        )

        row += 1

        self.lbl_changelog = ctk.CTkLabel(
            self,
            text=self.lang["changelog"]
        )
        self.lbl_changelog.grid(
            row=row, column=0, padx=10, pady=5, sticky="w"
        )

        self.changelog = ctk.CTkEntry(self)
        self.changelog.insert(0, "Version 1.0")
        self.changelog.grid(
            row=row, column=1, padx=10, pady=5, sticky="ew"
        )

        row += 1

        self.lbl_paks = ctk.CTkLabel(
            self,
            text=self.lang["paks_folder"]
        )
        self.lbl_paks.grid(
            row=row, column=0, padx=10, pady=5, sticky="w"
        )

        self.paks = ctk.CTkEntry(self)
        self.paks.grid(
            row=row, column=1, padx=10, pady=5, sticky="ew"
        )

        ctk.CTkButton(
            self,
            text="...",
            width=40,
            command=self.selecionar_paks
        ).grid(row=row, column=2, padx=10, pady=5)

        row += 1

        self.lbl_preview = ctk.CTkLabel(
            self,
            text=self.lang["preview_image"]
        )
        self.lbl_preview.grid(
            row=row, column=0, padx=10, pady=5, sticky="w"
        )

        self.preview = ctk.CTkEntry(self)
        self.preview.grid(
            row=row, column=1, padx=10, pady=5, sticky="ew"
        )

        ctk.CTkButton(
            self,
            text="...",
            width=40,
            command=self.selecionar_preview
        ).grid(row=row, column=2, padx=10, pady=5)

        row += 1

        self.lbl_visibility = ctk.CTkLabel(
            self,
            text=self.lang["visibility"]
        )
        self.lbl_visibility.grid(
            row=row, column=0, padx=10, pady=5, sticky="w"
        )

        self.visibility = ctk.CTkOptionMenu(
            self,
            values=[
                self.lang["public"],
                self.lang["friends"],
                self.lang["hidden"]
            ]
        )
        self.visibility.set(self.lang["hidden"])
        self.visibility.grid(row=row, column=1, sticky="w", padx=10, pady=5)

        row += 1

        self.btn_publicar = ctk.CTkButton(
            self,
            text=self.lang["publish"],
            command=self.publicar
        )
        self.btn_publicar.grid(
            row=row,
            column=1,
            pady=15
        )

        row += 1

        self.log = ctk.CTkTextbox(self, height=200)
        self.log.grid(
            row=row,
            column=0,
            columnspan=3,
            padx=10,
            pady=10,
            sticky="nsew"
        )

    def mudar_idioma(self, idioma):
        opcoes_antigas = self.visibility.cget("values")
        try:
            index_atual = opcoes_antigas.index(self.visibility.get())
        except ValueError:
            index_atual = 2

        self.lang = LANGUAGES[idioma]
        self.title(self.lang["title"])

        # Salva o novo idioma selecionado em disco
        self.salvar_configuracao(idioma)

        self.lbl_language.configure(text=self.lang["language"])
        self.lbl_steamcmd.configure(text=self.lang["steamcmd"])
        self.lbl_usuario.configure(text=self.lang["steam_user"])
        self.lbl_titulo.configure(text=self.lang["mod_title"])
        self.lbl_descricao.configure(text=self.lang["description"])
        self.lbl_changelog.configure(text=self.lang["changelog"])
        self.lbl_paks.configure(text=self.lang["paks_folder"])
        self.lbl_preview.configure(text=self.lang["preview_image"])
        self.lbl_visibility.configure(text=self.lang["visibility"])
        self.btn_publicar.configure(text=self.lang["publish"])

        novas_opcoes = [
            self.lang["public"],
            self.lang["friends"],
            self.lang["hidden"]
        ]
        
        self.visibility.configure(values=novas_opcoes)
        self.visibility.set(novas_opcoes[index_atual])

    def adicionar_log(self, texto):
        self.log.insert("end", texto + "\n")
        self.log.see("end")

    def selecionar_steamcmd(self):
        arquivo = filedialog.askopenfilename(
            filetypes=[("Executável", "*.exe")]
        )
        if arquivo:
            self.steamcmd.delete(0, "end")
            self.steamcmd.insert(0, arquivo)

    def selecionar_paks(self):
        pasta = filedialog.askdirectory()
        if pasta:
            self.paks.delete(0, "end")
            self.paks.insert(0, pasta)

    def selecionar_preview(self):
        arquivo = filedialog.askopenfilename(
            filetypes=[("PNG", "*.png")]
        )
        if arquivo:
            self.preview.delete(0, "end")
            self.preview.insert(0, arquivo)

    def gerar_vdf(self):
        vis = {
            self.lang["public"]: "0",
            self.lang["friends"]: "1",
            self.lang["hidden"]: "2"
        }[self.visibility.get()]

        conteudo = f'''
"workshopitem"
{{
    "appid" "{APPID}"
    "publishedfileid" ""
    "contentfolder" "{self.paks.get()}"
    "previewfile" "{self.preview.get()}"
    "visibility" "{vis}"
    "title" "{self.titulo.get()}"
    "description" "{self.descricao.get("1.0", "end").strip()}"
    "changenote" "{self.changelog.get()}"
}}
'''

        caminho = os.path.join(
            tempfile.gettempdir(),
            "workshop_item.vdf"
        )

        with open(caminho, "w", encoding="utf-8") as f:
            f.write(conteudo)

        return caminho

    def publicar(self):
        threading.Thread(
            target=self.upload,
            daemon=True
        ).start()

    def upload(self):
        try:
            vdf = self.gerar_vdf()

            comando = [
                self.steamcmd.get(),
                "+login",
                self.usuario.get(),
                "+workshop_build_item",
                vdf,
                "+quit"
            ]

            self.adicionar_log("Iniciando SteamCMD...")

            processo = subprocess.Popen(
                comando,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="ignore"
            )

            for linha in processo.stdout:
                self.adicionar_log(linha.rstrip())

            processo.wait()

            self.adicionar_log(
                f"Finalizado. Código de saída: {processo.returncode}"
            )

        except Exception as erro:
            self.adicionar_log(f"ERRO: {erro}")


if __name__ == "__main__":
    app = WorkshopUploader()
    app.mainloop()
