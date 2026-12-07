package com.thorbase.panel;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Paint;

/** Example: health, coins, room and one button. Copy and adapt for each game. */
public final class ExamplePanel extends PanelView {
    private static final float BTN_L = 60, BTN_T = 880, BTN_R = 1180, BTN_B = 1040;

    private final int[] state = new int[ExampleBridge.FIELDS];
    private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG);

    public ExamplePanel(Context context) {
        super(context);
    }

    private boolean playing() {
        return ExampleBridge.readState(state)
                && state[ExampleBridge.MAGIC] == ExampleBridge.MAGIC_VALUE
                && state[ExampleBridge.VERSION] == ExampleBridge.VERSION_VALUE
                && state[ExampleBridge.IN_GAME] != 0;
    }

    @Override protected void drawPanel(Canvas c) {
        if (!playing()) return; // title or video: black screen, no fake data

        int max = Math.max(1, state[ExampleBridge.MAX_HEALTH]);
        float fill = Math.max(0f, Math.min(1f, state[ExampleBridge.HEALTH] / (float) max));
        paint.setColor(Color.DKGRAY);
        c.drawRect(60, 60, 1180, 120, paint);
        paint.setColor(0xFFE53935);
        c.drawRect(60, 60, 60 + 1120 * fill, 120, paint);

        paint.setColor(Color.WHITE);
        paint.setTextSize(64);
        c.drawText("Coins: " + state[ExampleBridge.COINS], 60, 240, paint);
        c.drawText("Room: " + state[ExampleBridge.ROOM], 60, 340, paint);

        paint.setColor(0xFF1565C0);
        c.drawRect(BTN_L, BTN_T, BTN_R, BTN_B, paint);
        paint.setColor(Color.WHITE);
        c.drawText("Use potion", BTN_L + 40, BTN_T + 102, paint);
    }

    @Override protected void onTap(float x, float y) {
        if (playing() && x >= BTN_L && x <= BTN_R && y >= BTN_T && y <= BTN_B) {
            ExampleBridge.sendCommand(ExampleBridge.CMD_USE_ITEM, 0);
        }
    }
}
