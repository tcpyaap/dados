# Changelog

## [1.1.0] - 2026-01-16

### Melhorias

- ✅ **Detecção automática do FFmpeg**: Removido caminho hardcoded, agora detecta automaticamente
- ✅ **Validação de URL do YouTube**: Validação robusta de URLs do YouTube
- ✅ **Limpeza automática**: Remove arquivos temporários (.part) e jobs antigos
- ✅ **Segurança melhorada**: Proteção contra path traversal, validação de formatos
- ✅ **Rate limiting**: Proteção contra abuso de API
- ✅ **Otimização de I/O**: Salvamento de jobs throttled (máx 1x por segundo)
- ✅ **Encoding UTF-8**: Melhor suporte a caracteres especiais
- ✅ **Novos endpoints**: `/jobs` para listar jobs, `/cleanup` para limpeza manual
- ✅ **Logs melhorados**: Output detalhado do terminal nos logs de processamento

### Correções

- ✅ Corrigido problema de encoding em logs
- ✅ Corrigido salvamento excessivo de jobs
- ✅ Melhorado tratamento de erros
- ✅ Corrigida detecção de FFmpeg no Windows

### Mudanças Técnicas

- Adicionado módulo `cleanup.py` para gerenciamento de arquivos
- Melhorada função `find_ffmpeg()` para detecção automática
- Adicionado middleware de rate limiting
- Melhorada validação de URLs com regex
- Adicionado timestamp de criação nos jobs
