package com.thorbase.panel;

import android.content.Context;
import android.view.Surface;
import android.view.SurfaceHolder;
import android.view.SurfaceView;

/** Painel desenhado em Vulkan ou OpenGL pelo código nativo. */
public final class NativeSurfacePanel extends SurfaceView implements SurfaceHolder.Callback {

    /**
     * Recebe a superfície, ou null quando ela acaba.
     *
     * <p>Ao receber null, só retorne DEPOIS que o desenho nativo parar: o Android
     * destrói a superfície assim que a chamada volta. Limite a espera (ex.: 250 ms).
     */
    public interface Sink {
        void onSurface(Surface surface, int width, int height);
    }

    // Regra 9: só a superfície mais nova pode falar com o código nativo.
    private static int latest;
    private final int generation;
    private final Sink sink;

    public NativeSurfacePanel(Context context, Sink sink) {
        super(context);
        this.sink = sink;
        sink.onSurface(null, 0, 0); // solta a anterior, se ainda existir
        generation = ++latest;
        getHolder().addCallback(this);
    }

    @Override public void surfaceCreated(SurfaceHolder holder) {
    }

    @Override public void surfaceChanged(SurfaceHolder holder, int format, int w, int h) {
        if (generation == latest) sink.onSurface(holder.getSurface(), w, h);
    }

    @Override public void surfaceDestroyed(SurfaceHolder holder) {
        if (generation == latest) sink.onSurface(null, 0, 0);
    }
}
