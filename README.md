# Conferência JSON x banco de dados

Exercício em Python que compara as quantidades de um arquivo JSON com a soma registrada em um banco SQLite.

## Como usar

Requer apenas Python 3, sem bibliotecas externas.

```bash
python setup_db.py
python conferencia.py
```

Execute o `setup_db.py` **uma única vez**: cada execução insere os produtos novamente e dobra as quantidades. Para recomeçar, apague o arquivo `estoque.db`.

## Resultado com os dados de exemplo

| Código | JSON | Banco | Status |
| --- | ---: | ---: | --- |
| P001 | 15 | 15 | OK |
| P002 | 20 | 20 | OK |
| P003 | 99 | 10 | DIVERGENTE |

A divergência do P003 vem dos próprios dados de exemplo e demonstra a conferência.

## Organização dos arquivos

| Arquivo | Finalidade |
| --- | --- |
| `setup_db.py` | Cria o banco e insere os produtos |
| `dados.json` | Quantidades esperadas por código |
| `conferencia.py` | Compara o JSON com o banco |
