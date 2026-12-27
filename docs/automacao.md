# Automação de pesquisas

Opcional. O projeto inteiro funciona sem isso.

## Vale a pena?
| Situação | Use |
|---|---|
| Muitas grafias no mesmo formulário simples | automação |
| Site irregular, poucas buscas | você no navegador, com o Claude lendo |
| Ler documento, comparar homônimo, escolher grafia | Claude |
| Login, CAPTCHA, pagamento, pedido, declaração | só você |

## Avaliação do Playwright
Conferida na documentação oficial em 27/12/2026.

**A favor:** abre, preenche, espera, fotografa e baixa; roda igual no seu computador e na nuvem; acha campo pelo rótulo, o que aguenta mudança pequena no site.
**Contra:** baixa centenas de megabytes na instalação; roteiro quebra quando o site muda; muitos sites recusam programa.
**Decisão:** fica como módulo à parte. Só `navegador.py` depende dele.

| Onde o navegador roda | Vê seu login? | Observação |
|---|---|---|
| Chromium novo (padrão) | não | sem histórico; some ao fechar |
| Perfil separado (`--perfil`) | só o que você fez nele | pasta própria; um programa por vez |
| Seu Chrome aberto (`--cdp`) | sim, daquele perfil | só na mesma máquina; [menos fiel](https://playwright.dev/docs/api/class-browsertype#browser-type-connect-over-cdp) que os outros modos |
| Nuvem, sessão do Claude | não | outro computador, com a rede do ambiente |
| Navegador alugado na nuvem | só se você entrar lá | seus dados passam por outra empresa; não vem pronto aqui |

**Um programa na nuvem não alcança o Chrome do seu computador.** Para usar seu login, rode na sua máquina.

## Os três níveis
1. **Assistida.** `navegador.py plano` mostra o passo a passo. Você faz, e registra com `ga.py registrar`.
2. **Autorizada.** O programa faz as buscas num navegador limpo.
3. **Com a sua sessão.** O mesmo, num navegador em que **você** entrou.

## Passo a passo
```
pip install playwright
playwright install chromium

python3 scripts/navegador.py plano roteiro.json ../private-family-archive --pessoa P0001
python3 scripts/navegador.py autorizar roteiro.json ../private-family-archive --pessoa P0001
python3 scripts/navegador.py pesquisar roteiro.json ../private-family-archive --pessoa P0001 --ver
```
Copie o [modelo de roteiro](../templates/roteiro-de-automacao.json) e guarde os seus no arquivo privado. O `controle` é um nome que com certeza está na base: se ele não voltar, o zero não vale.

### Nível 3, com perfil separado
```
python3 scripts/navegador.py entrar meu-perfil https://site.exemplo
```
Você entra na janela que abrir. O programa não vê a senha. Depois, `--perfil meu-perfil` nos três comandos.

### Nível 3, no Chrome já aberto
Feche o Chrome e abra com uma pasta só para isso. O Chrome [não aceita mais](https://developer.chrome.com/blog/remote-debugging-port) essa porta no perfil comum.
```
google-chrome --remote-debugging-port=9222 --user-data-dir=$HOME/chrome-genealogia
```
No Mac, o programa é `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"`. Use `--cdp http://127.0.0.1:9222` nos três comandos. Enquanto a porta estiver aberta, qualquer programa da sua máquina controla esse navegador: feche ao terminar.

### Na nuvem
Numa sessão do Claude na nuvem, o Chromium já vem instalado. Se o Playwright do Python pedir outra versão, aponte a que existe: `GA_CHROMIUM=/opt/pw-browsers/chromium`. O site precisa estar liberado na rede do ambiente. Use só o nível 2: sessão com login não deve ficar num computador emprestado.

## A autorização
O plano diz navegador, sites, dados, se usa seu login, onde guarda e cada ação. O sim vale 24 horas, **só para aquele plano**: mudou um nome ou um passo, precisa de outro. Fica em `logs/automation/`, com as suas palavras.

- **Parar:** Ctrl+C, ou `navegador.py revogar ARQUIVO` em outra janela. Ele confere a cada passo.
- **Apagar o login:** `navegador.py revogar ARQUIVO --perfil meu-perfil`. Saia também pelo site, para encerrar lá.

## O que ele nunca faz
- Resolver CAPTCHA, disfarçar que é programa ou insistir em site que recusou.
- Digitar senha, CPF ou cartão; pagar, pedir certidão, aceitar termo, enviar declaração.
- Sair dos sites autorizados.
- Pesquisar pessoa viva.
- Dizer que duas pessoas são a mesma. Resultado achado entra como `inconclusivo`, a analisar.

Antes de buscar, ele confere a ficha da fonte, os termos de uso anotados, o `robots.txt` e se a busca já foi feita. No máximo 20 nomes por vez, com pausa entre eles.

## O que fica guardado
| O quê | Onde | Classe |
|---|---|---|
| Registro completo: pessoa, fonte, endereço, hora, termos, passos, resultado, erro | `research-log/runs/*/execucao.json` | registro |
| Tela de cada busca | ao lado | captura de tela |
| Arquivo baixado, só leitura, com hash | `documents/originals/` | documento original |
| Uma linha por busca | `research-log/searches.jsonl` | |

A tela prova o que o site mostrou naquele dia. **Não substitui o documento.** O arquivo baixado entra como `nao_lido` até alguém ler.

Sessões com login ficam em `~/.genealogia-aberta/perfis`, fora dos dois projetos, uma pasta por pessoa, fechada para outros usuários. Quem copia essa pasta [pode se passar por você](https://playwright.dev/docs/auth): não mande, não versione, não ponha em nuvem.
