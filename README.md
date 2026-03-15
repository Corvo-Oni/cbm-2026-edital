# CBM 2026 - Edital de Inscrição 🔥

Sistema de formulário para inscrições no Edital CBM 2026 com interface moderna e profissional.

## Descrição

Aplicação desktop desenvolvida em Python com CustomTkinter para gerenciar inscrições em um edital dos Bombeiros. Inclui formulário completo com validações, painel administrativo para visualizar dados e armazenamento em JSON.

## Funcionalidades

✅ **Formulário Completo**
- Nome completo
- Idade
- Disponibilidade (múltiplas opções)
- ID Discord
- Experiência anterior em bombeiros
- Motivação para ingressar

✅ **Validações**
- Limite de 255 caracteres por campo
- Campos obrigatórios
- Verificação de preenchimento completo

✅ **Painel Administrativo**
- Visualização de todas as inscrições
- Tabela organizada com todos os dados
- Acesso protegido por senha

✅ **Interface Moderna**
- Design dark mode elegante
- Cards coloridos e organizados
- Responsiva e intuitiva
- Icones para melhor UX

## Dependências

```bash
pip install customtkinter pillow
```

## Como Usar

1. Certifique-se de ter Python 3.8+ instalado
2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Coloque a imagem `bombeiros_sf.png` no mesmo diretório

4. Execute a aplicação:
```bash
python Grafica-bombeiro.py
```

## Acesso Admin

Clique no ícone ⚙️ para acessar o painel administrativo.

**Senha padrão:** `bombeirosCDB2026`

## Estrutura de Dados

As inscrições são salvas em `inscricoes_bombeiros_edital_2026.json` com a seguinte estrutura:

```json
{
  "nome": "João Silva",
  "idade": "25",
  "discord": "usuario#1234",
  "turnos": "Manhã, Tarde",
  "trabalhou_bombeiros": "Sim",
  "motivo": "Tenho paixão por ajudar a comunidade..."
}
```

## Autor

Desenvolvido para o Edital CBM 2026

## Licença

Todos os direitos reservados - CBM 2026
