# 3. Do jogo ao APK

[← Base técnica](README.md)

## As seis etapas

| Etapa | O que fazer | Terminou quando |
|---|---|---|
| **1. Base** | Conseguir o jogo rodando no PC com o projeto escolhido | Chega ao menu no PC |
| **2. Compilar** | Compilar o código para `arm64-v8a` com o NDK | Gera a biblioteca `.so` |
| **3. Iniciar** | App mínimo: tela cheia, paisagem, carrega a `.so` | Mostra a primeira imagem |
| **4. Jogar** | Controle, som, saves e seleção dos arquivos do jogo | Dá para jogar 30 minutos |
| **5. Duas telas** | Aplicar o [modelo](modelo_duas_telas/README.md) | O painel mostra dados reais |
| **6. Publicar** | Assinar, testar, escrever a ficha e os créditos | Passa no [checklist](06_testes.md) |

## Ferramentas

| Ferramenta | Versão usada no port de FF7 |
|---|---|
| JDK | 17 |
| Gradle / plugin Android | 8.9 / 8.7.3 |
| NDK | 28.2 (clang 19) |
| CMake | 3.30 |
| Plataforma Android | 35 |

> **Neste Mac falta o Android SDK com o NDK.** Já há JDK 21 (Homebrew), `adb`, `cmake` e `ninja`.

## Configuração mínima do app

```groovy
android {
    compileSdk 35
    defaultConfig {
        minSdk 26          // telas extras via ActivityOptions
        targetSdk 33       // o Android do Thor
        ndk { abiFilters 'arm64-v8a' }
    }
}
```

No `AndroidManifest.xml`, a activity do jogo precisa destes atributos. Sem o `configChanges`, ligar um controle ou girar a tela **reinicia o jogo**.

```xml
<activity
    android:name=".GameActivity"
    android:exported="true"
    android:screenOrientation="sensorLandscape"
    android:launchMode="singleTask"
    android:configChanges="orientation|screenSize|screenLayout|smallestScreenSize|keyboard|keyboardHidden|navigation|uiMode|density|fontScale|locale|layoutDirection" />
```

## Recompilação estática, por dentro

```mermaid
flowchart LR
    A[Executável original] --> B[Achar as funções]
    B --> C[Traduzir para C]
    C --> D[Compilar em ARM64]
    R[Runtime: vídeo, som,<br/>arquivos, controle] --> E
    D --> E[Biblioteca .so]
    E --> F[APK]
```

O **runtime** é a maior parte do trabalho: ele responde às chamadas que o jogo fazia ao console ou ao Windows.

### Onde o código do jogo é gerado

| Opção | Vantagem | Desvantagem | Exemplo |
|---|---|---|---|
| **No próprio Thor** | O APK não leva código do jogo; não precisa de PC | O APK carrega um compilador; leva minutos | FF VII, Bloodborne, Silksong |
| **No PC, pelo jogador** | APK simples | O jogador precisa de um PC | GTA V |
| **Antes, por nós** | Instala e joga | O APK contém código derivado do jogo: **maior risco legal** | Evitar |

**Nossa escolha padrão: no próprio Thor.**

## Armadilhas já descobertas

| Problema | Causa | Solução | Fonte |
|---|---|---|---|
| Tela preta, sem erro no log | O renderizador espera um aviso de "superfície pronta" que uma atualização do SDL apagou | Marque toda alteração feita em código de terceiros e confira após atualizar | Harvest Moon 64 |
| Jogo 32 bits falha ao reservar memória | O Android ocupa partes dos 4 GB baixos: `0x12C00000–0x32C00000` e a partir de `0x6FF00000` | Pôr a memória do jogo em `0x33000000–0x6B000000` | FF VII |
| Ponteiros inválidos em jogo 32 bits | `malloc` devolve endereços acima de 4 GB | Alocador próprio na faixa baixa | FF VII |
| Segunda partida trava | O jogo só inicializa uma vez por processo | Rodar o jogo em processo separado (`android:process=":game"`) | FF VII |
| Estouro de pilha | Código recompilado usa muita pilha | Thread do jogo com 64 MB de pilha | FF VII |
| Compilação quebra em ferramentas auxiliares | O build usa o clang do Android onde deveria usar o do PC | Separar ferramentas do PC e do Android | Banjo, HM64 |
| Erro de limite de texturas | GPUs móveis aceitam menos descritores | Reduzir o cache (RT64: de 8192 para 1024) | Harvest Moon 64 |
| Saves somem ao desinstalar | Ficam na pasta privada do app | Oferecer exportação ou pasta escolhida | Banjo |
| Controles só funcionam após tocar na tela | O jogo espera "captura do mouse" | Capturar automaticamente no Android | Metroid Hunters |

## Driver de vídeo

Os aparelhos Adreno podem usar o **Turnip**, driver livre, sem root, com a [libadrenotools](https://github.com/bylaws/libadrenotools) (BSD-2).

| Regra | Motivo |
|---|---|
| Comece com o driver do sistema | Menos variáveis ao investigar erros |
| Teste o Turnip se houver defeito gráfico | Alguns jogos do acervo só ficam corretos com ele |
| Permita voltar ao do sistema | Um driver ruim impede o app de abrir |

## Arquivos do jogo

1. Pedir o arquivo com o seletor do Android (`ACTION_OPEN_DOCUMENT`), sem permissão de armazenamento.
2. Conferir o **hash SHA-1 ou SHA-256** e avisar se a versão estiver errada.
3. Copiar para a pasta privada do app.
4. **Nunca** incluir ROM, ISO, BIOS ou arte extraída no APK ou neste repositório.
