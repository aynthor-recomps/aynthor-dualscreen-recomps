package com.thorbase.panel;

import android.content.Context;
import android.view.Surface;
import android.view.SurfaceHolder;
import android.view.SurfaceView;

/** Panel drawn in Vulkan or OpenGL by native code. */
public final class NativeSurfacePanel extends SurfaceView implements SurfaceHolder.Callback {

    /**
     * Receives the surface, or null when it ends.
     *
     * <p>On null, return only AFTER native drawing stops: Android destroys the
     * surface as soon as the call returns. Limit the wait (e.g. 250 ms).
     */
    public interface Sink {
        void onSurface(Surface surface, int width, int height);
    }

    // Rule 9: only the newest surface may talk to the native code.
    private static int latest;
    private final int generation;
    private final Sink sink;

    public NativeSurfacePanel(Context context, Sink sink) {
        super(context);
        this.sink = sink;
        sink.onSurface(null, 0, 0); // releases the previous one, if any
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
