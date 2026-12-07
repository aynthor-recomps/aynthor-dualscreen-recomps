# 6. Testes e depuração

[← Base técnica](README.md)

## Checklist para virar 🟢

**Instalação**
- [ ] Instala como um único APK
- [ ] Recusa arquivo errado com mensagem clara
- [ ] Atualiza por cima sem perder saves

**Jogo**
- [ ] 30 minutos seguidos sem travar
- [ ] Todos os botões, gatilhos e analógicos funcionam
- [ ] Som sem estalos, inclusive depois de salvar
- [ ] Salvar, fechar e continuar

**Tela de baixo**
- [ ] Tocar embaixo **não** tira o controle do jogo
- [ ] Apertar **B** várias vezes **não** fecha o painel
- [ ] Sem faixa preta e sem imagem esticada
- [ ] Ir para a tela inicial e voltar: o painel volta
- [ ] Fechar e abrir a tampa: o painel volta
- [ ] Na tela de título não aparecem dados falsos
- [ ] FPS com e sem painel praticamente iguais

## Ficha de teste

Copie para o README do jogo.

| Data | Modelo do Thor | Versão | Modo de desempenho | FPS médio | Problemas |
|---|---|---|---|---|---|
| | | | | | |

## Comandos

Instalar por cima da versão anterior:

```bash
adb install -r jogo.apk
```

Listar as telas (confira o número da tela de baixo e `FLAG_PRESENTATION`):

```bash
adb shell dumpsys display | grep -E "mDisplayId|FLAG_PRESENTATION|Screen-2"
```

Ver erros graves:

```bash
adb logcat -d | grep -E "FATAL EXCEPTION|AndroidRuntime|SIGSEGV"
```

Descobrir o identificador físico de cada tela, usado para capturar a imagem com `screencap -d`:

```bash
adb shell dumpsys SurfaceFlinger --display-id
```

## Sintoma e causa

| Sintoma | Primeira suspeita |
|---|---|
| O controle para depois de tocar embaixo | Faltou `FLAG_NOT_FOCUSABLE` |
| O painel some ao apertar B | Faltou `setCancelable(false)` |
| Tela de baixo preta após bloquear o aparelho | Superfície antiga apagou a nova (regra 9) |
| O app fecha ao minimizar | Painel não foi fechado em `onPause` |
| Imagem preta em cima, sem erro | Renderizador sem aviso de superfície pronta |
| Valores absurdos no painel | Ordem dos bytes ou versão errada do jogo |
| FPS cai com o painel | Desenho na thread do jogo ou acima de 30 fps |

## Sem o Thor em mãos

O [Showdown DS](https://github.com/castdrian/showdown-ds) tem scripts que criam um **Thor virtual** no emulador do Android Studio. Serve para o layout e o toque; não serve para medir desempenho nem testar driver de vídeo.
