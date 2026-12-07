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
 * Keeps a panel on the bottom screen. All methods run on the main thread.
 *
 * <p>In the game activity: call {@link #resume()} in onResume and {@link #pause()}
 * in onPause AND in onStop (screen savers may skip onPause).
 */
public final class PanelHost implements DisplayManager.DisplayListener {
    private static final String TAG = "PanelHost";

    /** Creates the panel content. Use the given context: it has the bottom screen density. */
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

    /** Safe to call more than once. */
    public void pause() {
        if (!running) return;
        running = false;
        displays.unregisterDisplayListener(this);
        hide();
    }

    /** The player's "turn off the bottom screen" option. */
    public void setEnabled(boolean value) {
        enabled = value;
        if (value) show(); else hide();
    }

    private void show() {
        if (!running || !enabled || panel != null) return;
        int gameDisplay = gameDisplayId();
        // Rule 4: search by category, never by a fixed number.
        for (Display d : displays.getDisplays(DisplayManager.DISPLAY_CATEGORY_PRESENTATION)) {
            // Rule 5: never cover the game.
            if (d.getDisplayId() != gameDisplay && showOn(d)) return;
        }
    }

    private boolean showOn(Display display) {
        final Panel p = new Panel(display);
        // Rule 7: the notice arrives after closing. If "panel" still points to p,
        // we did not close it: the system did. Reopen.
        p.setOnDismissListener(dialog -> {
            if (panel != p) return;
            panel = null;
            main.post(this::show);
        });
        try {
            p.show();
            panel = p;
            Log.i(TAG, "panel on display " + display.getDisplayId());
            return true;
        } catch (RuntimeException e) {
            // Rule 10: no panel, but the game goes on.
            Log.w(TAG, "could not open the panel", e);
            p.setOnDismissListener(null);
            try {
                p.dismiss();
            } catch (RuntimeException ignored) {
                // The window never existed.
            }
            return false;
        }
    }

    private void hide() {
        Panel p = panel;
        if (p == null) return;
        panel = null; // Rule 8: clear BEFORE closing.
        try {
            p.dismiss();
        } catch (RuntimeException e) {
            Log.w(TAG, "error closing the panel", e);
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
            setCancelable(false); // Rule 2: B does not close the panel.
            setContentView(factory.create(getContext()));
            Window w = getWindow();
            if (w == null) return;
            w.addFlags(WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE      // Rule 1
                    | WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);    // Rule 12
            fullscreen(w);                                                // Rule 3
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
