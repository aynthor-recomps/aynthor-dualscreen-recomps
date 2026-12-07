# 📺 Modelo de duas telas

Código para colocar um painel na tela de baixo do Thor. Escrito do zero, sem código de terceiros. A teoria está no [guia 4](../04_duas_telas.md).

> **Estado:** a parte C++ foi compilada e testada. A parte Java **ainda não foi compilada nem testada no Thor**, porque falta o Android SDK neste computador.

## Arquivos

| Arquivo | O que faz | Reutilizar |
|---|---|---|
| [PanelHost.java](java/com/thorbase/panel/PanelHost.java) | Abre, fecha e recupera o painel | Como está |
| [PanelView.java](java/com/thorbase/panel/PanelView.java) | Base para desenhar, com escala 1240 × 1080 | Como está |
| [NativeSurfacePanel.java](java/com/thorbase/panel/NativeSurfacePanel.java) | Alternativa para Vulkan ou OpenGL | Se precisar |
| [thor_panel.h](cpp/thor_panel.h) | Troca segura de dados entre jogo e painel | Como está |
| [ExamplePanel.java](java/com/thorbase/panel/ExamplePanel.java) | Painel de exemplo | **Copiar e adaptar** |
| [ExampleBridge.java](java/com/thorbase/panel/ExampleBridge.java) | Ligação Java com C++ | **Copiar e adaptar** |
| [example_state.h](cpp/example_state.h) | Dados do jogo e comandos | **Copiar e adaptar** |
| [example_jni.cpp](cpp/example_jni.cpp) | Ligação C++ com Java | **Copiar e adaptar** |
| [test_thor_panel.cpp](cpp/test_thor_panel.cpp) | Testes | Não vai no APK |

## Aplicar em um jogo

**1.** Copie `java/` e `cpp/` para o projeto Android e inclua `example_jni.cpp` no CMake.

**2.** Na activity do jogo:

```java
private PanelHost panel;

@Override protected void onCreate(Bundle b) {
    super.onCreate(b); // a biblioteca nativa já precisa estar carregada
    panel = new PanelHost(this, ExamplePanel::new);
}
@Override protected void onResume() { super.onResume(); panel.resume(); }
@Override protected void onPause()  { panel.pause(); super.onPause(); }
@Override protected void onStop()   { panel.pause(); super.onStop(); }
```

**3.** No laço principal do jogo, em C++, sempre na mesma thread. `jogo` e `usar_item` são do seu port:

```cpp
#include "example_state.h"

void cada_quadro() {
    while (auto cmd = g_commands.pop())
        if (cmd->type == 1) usar_item(cmd->arg);

    ExampleState s;
    s.in_game    = jogo.partida_ativa;
    s.health     = jogo.vida;
    s.max_health = jogo.vida_maxima;
    g_state.publish(s);
}
```

**4.** Troque os campos, o desenho e os botões pelos do seu jogo. Ao mudar um campo, altere `example_state.h` **e** `ExampleBridge.java`, na mesma ordem.

**5.** Se usar ProGuard/R8, preserve as classes com métodos `native`. Se trocar o pacote `com.thorbase.panel`, renomeie também as funções `Java_...` do C++.

## Rodar os testes

Dentro desta pasta:

```bash
clang++ -std=c++17 -O1 -fsanitize=thread cpp/test_thor_panel.cpp -o /tmp/thor_test && /tmp/thor_test
```
