package uz.informatika86.app;

import android.Manifest;
import android.app.ActivityManager;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.PackageInfo;
import android.content.pm.PackageManager;
import android.net.Uri;
import android.os.Build;
import android.os.VibrationEffect;
import android.os.Vibrator;
import android.provider.Settings;
import android.webkit.JavascriptInterface;

import androidx.core.content.FileProvider;

import org.json.JSONObject;

import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.ByteArrayOutputStream;
import java.nio.charset.StandardCharsets;

/** Veb-ilova (JS) va Android o'rtasidagi ko'prik: window.AndroidApp */
public class AppBridge {
    private final MainActivity act;

    AppBridge(MainActivity act) { this.act = act; }

    private SharedPreferences prefs() { return act.getSharedPreferences("i86", Context.MODE_PRIVATE); }

    @JavascriptInterface
    public String info() {
        try {
            PackageInfo pi = act.getPackageManager().getPackageInfo(act.getPackageName(), 0);
            JSONObject o = new JSONObject();
            o.put("platform", "android");
            o.put("versionName", pi.versionName);
            o.put("versionCode", Build.VERSION.SDK_INT >= 28 ? pi.getLongVersionCode() : pi.versionCode);
            o.put("sdk", Build.VERSION.SDK_INT);
            o.put("model", Build.MANUFACTURER + " " + Build.MODEL);
            return o.toString();
        } catch (Exception e) {
            return "{\"platform\":\"android\"}";
        }
    }

    // ---------- Natijalarni faylda saqlash (yangilanishda va WebView tozalanganda ham qoladi)
    @JavascriptInterface
    public boolean saveState(String json) {
        try {
            File dir = act.getFilesDir();
            File tmp = new File(dir, "state.json.tmp");
            try (FileOutputStream out = new FileOutputStream(tmp)) {
                out.write(json.getBytes(StandardCharsets.UTF_8));
                out.getFD().sync();
            }
            File dst = new File(dir, "state.json");
            if (dst.exists()) {
                File bak = new File(dir, "state.prev.json");
                bak.delete();
                dst.renameTo(bak);
            }
            return tmp.renameTo(dst);
        } catch (Exception e) {
            return false;
        }
    }

    @JavascriptInterface
    public String loadState() {
        for (String name : new String[]{"state.json", "state.prev.json"}) {
            File f = new File(act.getFilesDir(), name);
            if (!f.exists()) continue;
            try (FileInputStream in = new FileInputStream(f); ByteArrayOutputStream bos = new ByteArrayOutputStream()) {
                byte[] buf = new byte[8192];
                int n;
                while ((n = in.read(buf)) > 0) bos.write(buf, 0, n);
                String s = bos.toString("UTF-8");
                if (s.length() > 2) return s;
            } catch (Exception ignored) { }
        }
        return "";
    }

    // ---------- Qat'iy rejim: ilovani ekranga mahkamlash (screen pinning / lock task)
    @JavascriptInterface
    public void startStrict() {
        act.strictLocked = true;
        act.runOnUiThread(() -> {
            try { act.startLockTask(); } catch (Exception ignored) { }
        });
    }

    @JavascriptInterface
    public void stopStrict() {
        act.strictLocked = false;
        act.runOnUiThread(() -> {
            try { act.stopLockTask(); } catch (Exception ignored) { }
        });
    }

    @JavascriptInterface
    public boolean isPinned() {
        ActivityManager am = (ActivityManager) act.getSystemService(Context.ACTIVITY_SERVICE);
        if (am == null) return false;
        if (Build.VERSION.SDK_INT >= 23) return am.getLockTaskModeState() != ActivityManager.LOCK_TASK_MODE_NONE;
        //noinspection deprecation
        return am.isInLockTaskMode();
    }

    @JavascriptInterface
    public void openSecuritySettings() {
        act.runOnUiThread(() -> {
            try { act.startActivity(new Intent(Settings.ACTION_SECURITY_SETTINGS)); } catch (Exception ignored) { }
        });
    }

    // ---------- Kunlik eslatma
    @JavascriptInterface
    public boolean setReminder(boolean on, int hour, int minute) {
        prefs().edit().putBoolean("remind_on", on).putInt("remind_h", hour).putInt("remind_m", minute).apply();
        if (on && Build.VERSION.SDK_INT >= 33
                && act.checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) {
            act.runOnUiThread(() -> act.requestPermissions(new String[]{Manifest.permission.POST_NOTIFICATIONS}, MainActivity.REQ_NOTIF));
        }
        ReminderReceiver.schedule(act);
        return true;
    }

    /** JS bugungi holatni xabar qiladi: maqsad bajarilgan bo'lsa, eslatma yuborilmaydi. */
    @JavascriptInterface
    public void setDayStatus(String day, int done, int goal) {
        prefs().edit().putString("day", day).putInt("done", done).putInt("goal", goal).apply();
    }

    // ---------- Zaxira nusxa: faylni ulashish (Telegram, Drive, Fayllar...)
    @JavascriptInterface
    public boolean shareBackup(String json, String fileName) {
        try {
            File dir = new File(act.getCacheDir(), "backup");
            if (!dir.exists() && !dir.mkdirs()) return false;
            File f = new File(dir, fileName.replaceAll("[^A-Za-z0-9._-]", "_"));
            try (FileOutputStream out = new FileOutputStream(f)) { out.write(json.getBytes(StandardCharsets.UTF_8)); }
            Uri uri = FileProvider.getUriForFile(act, act.getPackageName() + ".fileprovider", f);
            Intent send = new Intent(Intent.ACTION_SEND);
            send.setType("application/json");
            send.putExtra(Intent.EXTRA_STREAM, uri);
            send.putExtra(Intent.EXTRA_SUBJECT, "Informatika 86+ zaxira nusxasi");
            send.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
            act.runOnUiThread(() -> act.startActivity(Intent.createChooser(send, "Zaxira nusxani saqlash")));
            return true;
        } catch (Exception e) {
            return false;
        }
    }

    @JavascriptInterface
    public void vibrate(int ms) {
        try {
            Vibrator v = (Vibrator) act.getSystemService(Context.VIBRATOR_SERVICE);
            if (v == null) return;
            if (Build.VERSION.SDK_INT >= 26) v.vibrate(VibrationEffect.createOneShot(ms, VibrationEffect.DEFAULT_AMPLITUDE));
            else v.vibrate(ms);
        } catch (Exception ignored) { }
    }
}
