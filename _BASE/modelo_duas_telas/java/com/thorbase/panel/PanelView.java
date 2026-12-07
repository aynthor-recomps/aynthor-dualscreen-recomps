package com.thorbase.panel;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Color;
import android.view.MotionEvent;
import android.view.View;

/**
 * Base para painéis desenhados com Canvas a cerca de 30 fps.
 *
 * <p>Desenhe sempre como se a tela tivesse 1240 x 1080: em outro tamanho a
 * imagem é reduzida ou ampliada sem deformar (regra 11).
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

    /** Desenha um quadro. Não acesse a memória do jogo aqui: leia a foto do estado. */
    protected abstract void drawPanel(Canvas canvas);

    /** Toque simples, em coordenadas de 1240 x 1080. */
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
