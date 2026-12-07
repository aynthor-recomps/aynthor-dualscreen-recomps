package com.thorbase.panel;

import android.app.Activity;
import android.app.Presentation;
import android.content.Context;
import android.hardware.display.DisplayManager;
import android.os.Build;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.util.Log;
import android.view.Display;
import android.view.View;
import android.view.Window;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.view.WindowManager;

/**
 * Mantém um painel na tela de baixo. Todos os métodos rodam na thread principal.
 *
 * <p>Na activity do jogo: chame {@link #resume()} em onResume e {@link #pause()}
 * em onPause E em onStop (proteções de tela podem pular o onPause).
 */
public final class PanelHost implements DisplayManager.DisplayListener {
    private static final String TAG = "PanelHost";

    /** Cria o conteúdo do painel. Use o contexto recebido: ele tem a densidade da tela de baixo. */
    public interface PanelFactory {
        View create(Context displayContext);
    }

    private final Activity activity;
    private final PanelFactory factory;
    private final DisplayManager displays;
    private final Handler main = new Handler(Looper.getMainLooper());
    private Panel panel;
    private boolean running;
    private boolean enabled = true;

    public PanelHost(Activity activity, PanelFactory factory) {
        this.activity = activity;
        this.factory = factory;
        this.displays = (DisplayManager) activity.getSystemService(Context.DISPLAY_SERVICE);
    }

    public void resume() {
        if (running) return;
        running = true;
        displays.registerDisplayListener(this, main);
        show();
    }

    /** Pode ser chamado mais de uma vez. */
    public void pause() {
        if (!running) return;
        running = false;
        displays.unregisterDisplayListener(this);
        hide();
    }

    /** Opção "desligar a tela de baixo" do jogador. */
    public void setEnabled(boolean value) {
        enabled = value;
        if (value) show(); else hide();
    }

    private void show() {
        if (!running || !enabled || panel != null) return;
        int gameDisplay = gameDisplayId();
        // Regra 4: buscar por categoria, nunca por número fixo.
        for (Display d : displays.getDisplays(DisplayManager.DISPLAY_CATEGORY_PRESENTATION)) {
            // Regra 5: nunca cobrir o jogo.
            if (d.getDisplayId() != gameDisplay && showOn(d)) return;
        }
    }

    private boolean showOn(Display display) {
        final Panel p = new Panel(display);
        // Regra 7: o aviso chega depois do fechamento. Se "panel" ainda aponta
        // para p, não fomos nós que fechamos: foi o sistema. Reabrir.
        p.setOnDismissListener(dialog -> {
            if (panel != p) return;
            panel = null;
            main.post(this::show);
        });
        try {
            p.show();
            panel = p;
            Log.i(TAG, "painel na tela " + display.getDisplayId());
            return true;
        } catch (RuntimeException e) {
            // Regra 10: sem painel, mas o jogo continua.
            Log.w(TAG, "não foi possível abrir o painel", e);
            p.setOnDismissListener(null);
            try {
                p.dismiss();
            } catch (RuntimeException ignored) {
                // A janela nem chegou a existir.
            }
            return false;
        }
    }

    private void hide() {
        Panel p = panel;
        if (p == null) return;
        panel = null; // Regra 8: limpar ANTES de fechar.
        try {
            p.dismiss();
        } catch (RuntimeException e) {
            Log.w(TAG, "erro ao fechar o painel", e);
        }
    }

    @SuppressWarnings("deprecation")
    private int gameDisplayId() {
        Display d = Build.VERSION.SDK_INT >= Build.VERSION_CODES.R
                ? activity.getDisplay()
                : activity.getWindowManager().getDefaultDisplay();
        return d != null ? d.getDisplayId() : Display.DEFAULT_DISPLAY;
    }

    @Override public void onDisplayAdded(int id) {
        show();
    }

    @Override public void onDisplayRemoved(int id) {
        if (panel != null && panel.getDisplay().getDisplayId() == id) hide();
    }

    @Override public void onDisplayChanged(int id) {
    }

    private final class Panel extends Presentation {
        Panel(Display display) {
            super(activity, display);
        }

        @Override protected void onCreate(Bundle state) {
            super.onCreate(state);
            setCancelable(false); // Regra 2: B não fecha o painel.
            setContentView(factory.create(getContext()));
            Window w = getWindow();
            if (w == null) return;
            w.addFlags(WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE      // Regra 1
                    | WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);    // Regra 12
            fullscreen(w);                                                // Regra 3
        }
    }

    @SuppressWarnings("deprecation")
    private static void fullscreen(Window w) {
        View decor = w.getDecorView();
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
            w.setDecorFitsSystemWindows(false);
            WindowInsetsController c = decor.getWindowInsetsController();
            if (c != null) {
                c.hide(WindowInsets.Type.systemBars());
                c.setSystemBarsBehavior(
                        WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
            }
        } else {
            decor.setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
                    | View.SYSTEM_UI_FLAG_FULLSCREEN
                    | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
                    | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
                    | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN
                    | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
        }
    }
}
