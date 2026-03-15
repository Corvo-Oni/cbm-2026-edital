# 📤 Instruções para Subir para o GitHub

Seu repositório git foi criado e o commit inicial foi feito! Siga os passos abaixo para subir para o GitHub:

## Passo 1: Criar um repositório no GitHub

1. Acesse https://github.com/new
2. Preencha os dados:
   - **Repository name:** `cbm-2026-edital` (ou outro nome que preferir)
   - **Description:** "Sistema de inscrição para o Edital CBM 2026"
   - **Visibilidade:** Public ou Private (sua escolha)
3. **Não** inicialize com README, .gitignore ou licença
4. Clique em "Create repository"

## Passo 2: Conectar seu repositório local ao GitHub

Após criar o repositório, você receberá um comando. Execute no PowerShell:

```powershell
cd "c:\Users\N0X13\Desktop\Python"
git branch -M main
git remote add origin https://github.com/SEU_USUARIO/cbm-2026-edital.git
git push -u origin main
```

Substitua `SEU_USUARIO` pelo seu username do GitHub.

## Passo 3: Autenticação (se solicitado)

Se o Git pedir autenticação:
- **Opção 1:** Use seu username e Personal Access Token (PAT)
  1. Acesse https://github.com/settings/tokens
  2. Crie um novo token com permissão `repo`
  3. Use o token como senha
  
- **Opção 2:** Autentique via Credential Manager do Windows

## ✅ Pronto!

Seu código estará disponível no GitHub! Você pode:
- Compartilhar o link do repositório
- Comitar novas mudanças com: `git commit -m "descrição"`
- Fazer push com: `git push`

## Dúvidas?

Para mais informações:
- [Documentação do Git](https://git-scm.com/doc)
- [GitHub Docs](https://docs.github.com)
