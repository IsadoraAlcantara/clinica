# Clínica — demonstração de agendamento

Página Vue 3 simples para enviar uma consulta ao Django REST Framework. O MySQL chama `f_ValidarPlanoPaciente` pelo trigger `trg_consulta_before_insert` e preenche os campos automáticos.

## Preparar o banco

1. Prepare as tabelas e os dados no schema MySQL `clinica_v6`.
2. O schema pode não conter a função nem o trigger. [`database/routines.sql`](database/routines.sql) segue a consulta enviada e começa removendo as rotinas existentes com esses nomes para recriá-las. Execute-o apenas no schema `clinica_v6` quando quiser substituir essas rotinas.
3. Configure as variáveis locais conforme `.env.exemple` e inicie Django na porta 8000:

```powershell
uv run python manage.py runserver
```

O SQL incluído segue a consulta enviada: paciente e plano precisam estar associados e `data_validade` deve ser igual ou posterior à data da consulta. A função não verifica `data_inicio`. O trigger aplica a regra ao inserir a consulta e, se `cod_tratamento` estiver nulo, cria um tratamento ativo para o paciente. Também preenche data de criação e status quando nulos.

## Iniciar o frontend

Em outro terminal:

```powershell
cd frontend
npm install
npm run dev
```

Abra o endereço local informado pelo Vite (normalmente `http://localhost:5173`). Para apontar para outra API, copie `frontend/.env.example` para `frontend/.env.local` e ajuste `VITE_API_URL`.

## Usar a página

Preencha os códigos do paciente, plano, especialidade, sala e profissional junto com a data e o valor. Os valores iniciais seguem o exemplo da consulta SQL. Ao clicar em **Criar consulta**, o trigger valida o plano e cria o tratamento e os campos automáticos. A página mostra os valores gravados, equivalentes ao `SELECT` do exemplo.
