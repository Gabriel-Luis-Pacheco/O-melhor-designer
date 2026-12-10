# Distribuição CORE: rápida e com anti-slop essencial

O repositório FULL preserva todos os espelhos e bibliotecas de terceiros. O pacote CORE é menor e inclui os arquivos próprios da Design OS **mais dois snapshots de referência MIT selecionados**, necessários para que a skill consiga consultar o anti-slop sem baixar os grandes repositórios upstream.

## Gerar e instalar

```bash
python scripts/build_core_package.py --output dist/design-os-prime-core.zip
```

O workflow de validação gera o mesmo tipo de ZIP como artefato `design-os-prime-core` em Actions. Extraia-o num diretório de skills permitido pelo seu agente, preservando a pasta `skills/studio-grade-web-transformation/`; consulte a documentação de instalação do agente para o local exato. O `PACKAGE_MANIFEST.json` contém hash SHA-256 de cada arquivo e limites explícitos.

### O que o CORE inclui

- `vendor/slop-patterns/`: o catálogo MIT completo v1.12.0 (575 padrões, dados/taxonomia/citação/proveniência).
- `vendor/anti-ai-slop-muris11/`: a taxonomia MIT complementar P0–P6, com licença e proveniência.
- SKILL.md, referências próprias, scripts, templates, fixtures, exemplos e pesquisa própria.

### O que continua excluído

Todos os outros diretórios `vendor/`, incluindo mirrors de repositórios, skills externas, Revenue-Centric Design, CLIs e executáveis externos. O CORE **não inclui** o scanner proprietário Slop Score, não configura MCP e não instala nem executa ferramentas de terceiros.

## Comportamento seguro no CORE

- Se um caminho externo não estiver no manifesto ou estiver ausente, marque-o como `UNAVAILABLE`. Não declare que um motor, CLI, detector, hook ou MCP foi instalado.
- Os dois catálogos anti-slop são **dados de referência**, não um veredito automático. Use os IDs e grupos relevantes; 473 padrões do catálogo Slop Patterns estão marcados como exigindo julgamento humano.
- O filtro ativo e a atualização futura de ondas ficam em `references/ai-slop-evolution-watch.md`; o catálogo completo é roteado por `references/complete-slop-catalog-routing.md`.
- Se precisar de outro código/asset de fornecedor, obtenha a fonte autorizada conforme a licença e valide segurança antes de executar.
- Esse pacote não comprova qualidade visual, compatibilidade de todas as dependências ou superioridade sobre outras skills.

O script gera arquivos em ordem/timestamp fixos para reprodução bit a bit com entradas idênticas. A suíte verifica determinismo, manifest hashes, inclusão seletiva dos dois datasets e exclusão de outros diretórios vendor.
