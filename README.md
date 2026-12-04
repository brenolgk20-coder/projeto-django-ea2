# Sistema de Cadastro de Produtos — Django (EA2)

Aplicação web desenvolvida em **Python** e **Django** para o cadastro e listagem de produtos sem dependência do Django Admin, utilizando herança de templates (`base.html`), `ModelForm` (`ProdutoForm`) e views personalizadas (`produto_new`).

## Funcionalidades
- **Modelo `Produto`:** Atributos `nome`, `descricao`, `preco` e `validade`.
- **Herança de Templates (`base.html`):** Layout base reutilizável com `{% block content %}`.
- **Formulário `ProdutoForm`:** Validação e renderização automática a partir do modelo.
- **View `produto_new`:** Processamento de requisições GET/POST e persistência no banco SQLite3.

## Como Executar
```bash
git clone https://github.com
cd projeto-django-ea2
pip install django
python manage.py migrate
python manage.py runserver
```
Acesse no navegador: `http://localhost:8000/`
