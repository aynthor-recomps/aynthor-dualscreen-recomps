package com.thorbase.panel;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Color;
import android.view.MotionEvent;
import android.view.View;

/**
 * Base for panels drawn with Canvas at about 30 fps.
 *
 * <p>Always draw as if the screen were 1240 x 1080: at any other size the
 * image is scaled without distortion (rule 11).
 */
public abstract class PanelView extends View {
    public static final int WIDTH = 1240;
    public static final int HEIGHT = 1080;
    private static final int FRAME_MS = 33;

    private float scale = 1f;
    private float offsetX;
    private float offsetY;

    protected PanelView(Context context) {
        super(context);
        setBackgroundColor(Color.BLACK);
    }

    /** Draws one frame. Do not touch the game memory here: read the state snapshot. */
    protected abstract void drawPanel(Canvas canvas);

    /** Single tap, in 1240 x 1080 coordinates. */
    protected abstract void onTap(float x, float y);

    @Override protected void onSizeChanged(int w, int h, int oldW, int oldH) {
        scale = Math.min(w / (float) WIDTH, h / (float) HEIGHT);
        offsetX = (w - WIDTH * scale) / 2f;
        offsetY = (h - HEIGHT * scale) / 2f;
    }

    @Override protected final void onDraw(Canvas canvas) {
        canvas.save();
        canvas.translate(offsetX, offsetY);
        canvas.scale(scale, scale);
        drawPanel(canvas);
        canvas.restore();
        postInvalidateDelayed(FRAME_MS);
    }

    @Override public boolean onTouchEvent(MotionEvent e) {
        if (e.getActionMasked() == MotionEvent.ACTION_UP && scale > 0) {
            onTap((e.getX() - offsetX) / scale, (e.getY() - offsetY) / scale);
        }
        return true;
    }
}
