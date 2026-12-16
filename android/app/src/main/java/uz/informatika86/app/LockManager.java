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
import android.provider.Settings;

import androidx.core.app.NotificationCompat;
import androidx.core.app.NotificationManagerCompat;

import org.json.JSONObject;

import java.text.SimpleDateFormat;
import java.util.Calendar;
import java.util.Date;
import java.util.Locale;

/**
 * Qat'iy rejim: har kuni belgilangan vaqtlarda ilova ochiladi va shart bajarilguncha
 * (kunlik XP maqsadi yoki qulfdan keyin +N XP) ekranga mahkamlanadi.
 * Holat SharedPreferences'da saqlanadi — ilova yopilsa yoki telefon qayta yoqilsa ham qoladi.
 */
public class LockManager extends BroadcastReceiver {
    static final String ACTION = "uz.informatika86.app.LOCK";
    static final String CHANNEL = "lock";
    static final int MAX_TIMES = 12;

    static SharedPreferences prefs(Context c) { return c.getSharedPreferences("i86", Context.MODE_PRIVATE); }

    static String today() { return new SimpleDateFormat("yyyy-MM-dd", Locale.US).format(new Date()); }

    static int doneToday(Context c) {
        SharedPreferences p = prefs(c);
        return today().equals(p.getString("day", "")) ? p.getInt("done", 0) : 0;
    }

    /** Qulf hozir faolmi? Muddat tugagan yoki shart bajarilgan bo'lsa, qulfni o'zi yechadi. */
    static boolean isActive(Context c) {
        SharedPreferences p = prefs(c);
        if (!p.getBoolean("lock_active", false)) return false;
        if (!p.getBoolean("strict_on", false)) { clear(c); return false; }
        long now = System.currentTimeMillis(), start = p.getLong("lock_start", now);
        int max = p.getInt("lock_max", 60);
        if (max > 0 && now >= start + max * 60_000L) { clear(c); return false; }
        if (conditionMet(c)) { clear(c); return false; }
        return true;
    }

    static boolean conditionMet(Context c) {
        SharedPreferences p = prefs(c);
        int need = p.getInt("lock_need", 0), done = doneToday(c), goal = p.getInt("goal", 50);
        if (need <= 0) return done >= goal;
        int base = today().equals(p.getString("lock_day", "")) ? p.getInt("lock_xp0", 0) : 0;
        return done - base >= need;
    }

    static long remainingMs(Context c) {
        SharedPreferences p = prefs(c);
        int max = p.getInt("lock_max", 60);
        if (max <= 0) return -1;
        return Math.max(0, p.getLong("lock_start", 0) + max * 60_000L - System.currentTimeMillis());
    }

    static void begin(Context c) {
        prefs(c).edit().putBoolean("lock_active", true).putLong("lock_start", System.currentTimeMillis())
                .putString("lock_day", today()).putInt("lock_xp0", doneToday(c)).apply();
    }

    static void clear(Context c) { prefs(c).edit().putBoolean("lock_active", false).apply(); }

    static JSONObject state(Context c) {
        JSONObject o = new JSONObject();
        try {
            SharedPreferences p = prefs(c);
            boolean active = isActive(c);
            o.put("active", active);
            o.put("start", p.getLong("lock_start", 0));
            o.put("max", p.getInt("lock_max", 60));
            o.put("need", p.getInt("lock_need", 0));
            o.put("xp0", today().equals(p.getString("lock_day", "")) ? p.getInt("lock_xp0", 0) : 0);
            o.put("remainMs", active ? remainingMs(c) : 0);
            o.put("emerg", p.getInt("emerg_count", 0));
            o.put("overlay", Build.VERSION.SDK_INT < 23 || Settings.canDrawOverlays(c));
            o.put("exact", canExact(c));
            o.put("next", nextFire(c));
        } catch (Exception ignored) { }
        return o;
    }

    // ---------- Rejalashtirish
    static boolean canExact(Context c) {
        if (Build.VERSION.SDK_INT < 31) return true;
        AlarmManager am = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE);
        return am != null && am.canScheduleExactAlarms();
    }

    static String[] times(Context c) {
        String s = prefs(c).getString("lock_times", "");
        return s.isEmpty() ? new String[0] : s.split(",");
    }

    static PendingIntent pi(Context c, int idx) {
        Intent i = new Intent(c, LockManager.class).setAction(ACTION).putExtra("idx", idx);
        int flags = PendingIntent.FLAG_UPDATE_CURRENT | (Build.VERSION.SDK_INT >= 23 ? PendingIntent.FLAG_IMMUTABLE : 0);
        return PendingIntent.getBroadcast(c, 100 + idx, i, flags);
    }

    static long nextAt(String hhmm) {
        String[] a = hhmm.trim().split(":");
        Calendar cal = Calendar.getInstance();
        cal.set(Calendar.HOUR_OF_DAY, Integer.parseInt(a[0]));
        cal.set(Calendar.MINUTE, Integer.parseInt(a[1]));
        cal.set(Calendar.SECOND, 0);
        cal.set(Calendar.MILLISECOND, 0);
        if (cal.getTimeInMillis() <= System.currentTimeMillis() + 1000) cal.add(Calendar.DAY_OF_YEAR, 1);
        return cal.getTimeInMillis();
    }

    static long nextFire(Context c) {
        if (!prefs(c).getBoolean("strict_on", false)) return 0;
        long best = 0;
        for (String t : times(c)) {
            try { long x = nextAt(t); if (best == 0 || x < best) best = x; } catch (Exception ignored) { }
        }
        return best;
    }

    static void scheduleAll(Context c) {
        AlarmManager am = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE);
        if (am == null) return;
        for (int i = 0; i < MAX_TIMES; i++) am.cancel(pi(c, i));
        if (!prefs(c).getBoolean("strict_on", false)) return;
        String[] ts = times(c);
        for (int i = 0; i < ts.length && i < MAX_TIMES; i++) scheduleOne(c, am, i, ts[i]);
    }

    static void scheduleOne(Context c, AlarmManager am, int i, String t) {
        long at;
        try { at = nextAt(t); } catch (Exception e) { return; }
        PendingIntent p = pi(c, i);
        try {
            if (canExact(c) && Build.VERSION.SDK_INT >= 23) am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, p);
            else if (Build.VERSION.SDK_INT >= 23) am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, p);
            else am.setExact(AlarmManager.RTC_WAKEUP, at, p);
        } catch (SecurityException e) {
            if (Build.VERSION.SDK_INT >= 23) am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, p);
        }
    }

    // ---------- Belgilangan vaqt keldi
    @Override
    public void onReceive(Context c, Intent intent) {
        String a = intent.getAction();
        if (ACTION.equals(a)) fire(c);
        scheduleAll(c); // keyingi kunga (va qayta yoqilganda) qayta rejalashtirish
    }

    static void fire(Context c) {
        SharedPreferences p = prefs(c);
        if (!p.getBoolean("strict_on", false)) return;
        if (isActive(c)) { open(c, true); return; }
        int skip = p.getInt("lock_skip", 30);
        long last = p.getLong("last_practice", 0);
        if (skip > 0 && System.currentTimeMillis() - last < skip * 60_000L) return; // yaqinda mashq qilgan
        if (p.getInt("lock_need", 0) <= 0 && doneToday(c) >= p.getInt("goal", 50)) return; // bugungi maqsad bajarilgan
        begin(c);
        open(c, true);
    }

    /** Ilovani ochadi. Android 10+ da fon rejimidan ochish uchun «Boshqa ilovalar ustidan» ruxsati kerak;
     *  ruxsat bo'lmasa, to'liq ekranli bildirishnoma ishlatiladi. */
    static void open(Context c, boolean notify) {
        Intent open = new Intent(c, MainActivity.class)
                .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_REORDER_TO_FRONT)
                .putExtra("lock", true);
        boolean canStart = Build.VERSION.SDK_INT < 29 || Settings.canDrawOverlays(c);
        if (canStart) {
            try { c.startActivity(open); } catch (Exception ignored) { }
        }
        if (!notify) return;
        NotificationManager nm = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE);
        if (Build.VERSION.SDK_INT >= 26 && nm != null && nm.getNotificationChannel(CHANNEL) == null) {
            NotificationChannel ch = new NotificationChannel(CHANNEL, "Qat'iy rejim", NotificationManager.IMPORTANCE_HIGH);
            ch.setDescription("Belgilangan vaqtda mashqni boshlash");
            nm.createNotificationChannel(ch);
        }
        int flags = PendingIntent.FLAG_UPDATE_CURRENT | (Build.VERSION.SDK_INT >= 23 ? PendingIntent.FLAG_IMMUTABLE : 0);
        PendingIntent content = PendingIntent.getActivity(c, 3, open, flags);
        SharedPreferences p = prefs(c);
        int need = p.getInt("lock_need", 0);
        String text = need > 0 ? "Mashq vaqti! Qulf ochilishi uchun " + need + " XP to'plang."
                : "Mashq vaqti! Bugungi maqsad: " + p.getInt("goal", 50) + " XP (hozir " + doneToday(c) + ").";
        NotificationCompat.Builder b = new NotificationCompat.Builder(c, CHANNEL)
                .setSmallIcon(R.drawable.ic_stat_notify)
                .setContentTitle("🔒 Informatika 86+")
                .setContentText(text)
                .setContentIntent(content)
                .setFullScreenIntent(content, true)
                .setCategory(NotificationCompat.CATEGORY_ALARM)
                .setPriority(NotificationCompat.PRIORITY_HIGH)
                .setAutoCancel(true);
        try { NotificationManagerCompat.from(c).notify(8, b.build()); } catch (SecurityException ignored) { }
    }
}
