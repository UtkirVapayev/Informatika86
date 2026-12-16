package uz.informatika86.app;

import android.app.AlarmManager;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Build;

import androidx.core.app.NotificationCompat;
import androidx.core.app.NotificationManagerCompat;

import java.text.SimpleDateFormat;
import java.util.Calendar;
import java.util.Date;
import java.util.Locale;

/** Kunlik eslatma: belgilangan vaqtda, bugungi maqsad bajarilmagan bo'lsa bildirishnoma chiqaradi. */
public class ReminderReceiver extends BroadcastReceiver {
    static final String ACTION = "uz.informatika86.app.REMIND";
    static final String CHANNEL = "daily";

    @Override
    public void onReceive(Context ctx, Intent intent) {
        String a = intent.getAction();
        if (ACTION.equals(a)) notifyIfNeeded(ctx);
        schedule(ctx); // keyingi kunga qayta rejalashtirish (qayta yoqilganda ham)
    }

    static PendingIntent alarmIntent(Context ctx) {
        Intent i = new Intent(ctx, ReminderReceiver.class).setAction(ACTION);
        int flags = PendingIntent.FLAG_UPDATE_CURRENT | (Build.VERSION.SDK_INT >= 23 ? PendingIntent.FLAG_IMMUTABLE : 0);
        return PendingIntent.getBroadcast(ctx, 1, i, flags);
    }

    static void schedule(Context ctx) {
        SharedPreferences p = ctx.getSharedPreferences("i86", Context.MODE_PRIVATE);
        AlarmManager am = (AlarmManager) ctx.getSystemService(Context.ALARM_SERVICE);
        if (am == null) return;
        PendingIntent pi = alarmIntent(ctx);
        am.cancel(pi);
        if (!p.getBoolean("remind_on", false)) return;
        Calendar c = Calendar.getInstance();
        c.set(Calendar.HOUR_OF_DAY, p.getInt("remind_h", 19));
        c.set(Calendar.MINUTE, p.getInt("remind_m", 0));
        c.set(Calendar.SECOND, 0);
        c.set(Calendar.MILLISECOND, 0);
        if (c.getTimeInMillis() <= System.currentTimeMillis() + 1000) c.add(Calendar.DAY_OF_YEAR, 1);
        if (Build.VERSION.SDK_INT >= 23) am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, c.getTimeInMillis(), pi);
        else am.set(AlarmManager.RTC_WAKEUP, c.getTimeInMillis(), pi);
    }

    static void notifyIfNeeded(Context ctx) {
        SharedPreferences p = ctx.getSharedPreferences("i86", Context.MODE_PRIVATE);
        String today = new SimpleDateFormat("yyyy-MM-dd", Locale.US).format(new Date());
        int goal = p.getInt("goal", 20);
        int done = today.equals(p.getString("day", "")) ? p.getInt("done", 0) : 0;
        if (done >= goal) return;

        NotificationManager nm = (NotificationManager) ctx.getSystemService(Context.NOTIFICATION_SERVICE);
        if (Build.VERSION.SDK_INT >= 26 && nm != null && nm.getNotificationChannel(CHANNEL) == null) {
            NotificationChannel ch = new NotificationChannel(CHANNEL, "Kunlik eslatma", NotificationManager.IMPORTANCE_DEFAULT);
            ch.setDescription("Kunlik maqsadni eslatish");
            nm.createNotificationChannel(ch);
        }
        Intent open = new Intent(ctx, MainActivity.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_CLEAR_TOP);
        int flags = PendingIntent.FLAG_UPDATE_CURRENT | (Build.VERSION.SDK_INT >= 23 ? PendingIntent.FLAG_IMMUTABLE : 0);
        PendingIntent content = PendingIntent.getActivity(ctx, 2, open, flags);
        String text = done == 0
                ? "Bugun hali mashq qilmadingiz. Maqsad: " + goal + " ta savol."
                : "Bugun " + done + " / " + goal + " savol. Yana " + (goal - done) + " ta qoldi!";
        NotificationCompat.Builder b = new NotificationCompat.Builder(ctx, CHANNEL)
                .setSmallIcon(R.drawable.ic_stat_notify)
                .setContentTitle("Informatika 86+")
                .setContentText(text)
                .setContentIntent(content)
                .setAutoCancel(true)
                .setPriority(NotificationCompat.PRIORITY_DEFAULT);
        try {
            NotificationManagerCompat.from(ctx).notify(7, b.build());
        } catch (SecurityException ignored) { }
    }
}
