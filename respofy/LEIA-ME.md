# Respofy · versão de leitura

Link fixo: https://mariaisadora-prog.github.io/respofy/ (repositório respofy, que carrega este arquivo)

Não apagar esta pasta: o link do repositório respofy lê o `index.html` daqui.

- `index.html`: página de leitura (Equipe, Reputação, Estrelas, Relatório + PDF). Sem login, sem gravação.
- `template.html`: layout do Respofy com o marcador `__DADOS__`.
- `gerar.py`: monta o `index.html` a partir de um dump do ArtifactData.

## Atualização (feita pela rodada diária)
1. Baixar as coleções avaliacoes, respostas, mencoes, funcionarios e reputacao do Respofy com ArtifactData (out_dir = `dump/<colecao>/`).
2. `python3 gerar.py dump respofy/index.html`
3. Enviar o `index.html` para este mesmo caminho (`respofy/index.html`, branch master). O link não muda.

Ficam de fora: rascunhos e textos de resposta, nomes completos, avatares, sugestões e rodadas.
Se o layout do Respofy mudar, gerar um novo `template.html` a partir da página oficial.
