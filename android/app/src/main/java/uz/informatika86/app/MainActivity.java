package uz.informatika86.app;

import android.app.Activity;
import android.content.Intent;
import android.net.Uri;
import android.app.ActivityManager;
import android.content.Context;
import android.os.Build;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import androidx.webkit.WebViewAssetLoader;

/**
 * Informatika 86+ — asosiy oyna. Veb-ilova APK ichidagi assets/www dan ochiladi
 * (internet kerak emas). Ma'lumotlar WebView xotirasida va files/state.json da saqlanadi.
 */
public class MainActivity extends Activity {
    static final String START_URL = "https://appassets.androidplatform.net/assets/www/index.html";
    static final int REQ_FILE = 41;
    static final int REQ_NOTIF = 42;

    WebView web;
    ValueCallback<Uri[]> fileCallback;
    /** Qat'iy rejim JS tomonidan yoqilganda true: orqaga tugmasi ilovadan chiqarmaydi. */
    volatile boolean strictLocked = false;
    /** 112 ga qo'ng'iroq yoki tizim sozlamalari ochilganda shu vaqtgacha ilovaga qaytarilmaydi. */
    volatile long allowLeaveUntil = 0;
    final Handler ui = new Handler(Looper.getMainLooper());
    boolean resumed = false;

    boolean pinned() {
        ActivityManager am = (ActivityManager) getSystemService(Context.ACTIVITY_SERVICE);
        if (am == null) return false;
        if (Build.VERSION.SDK_INT >= 23) return am.getLockTaskModeState() != ActivityManager.LOCK_TASK_MODE_NONE;
        //noinspection deprecation
        return am.isInLockTaskMode();
    }

    /** Qulf holatini qo'llaydi: faol bo'lsa ekranga mahkamlaydi, bo'lmasa yechadi. */
    void applyLock() {
        boolean active = LockManager.isActive(this);
        strictLocked = active;
        if (active && !pinned() && SystemClock.elapsedRealtime() > allowLeaveUntil) {
            try { startLockTask(); } catch (Exception ignored) { }
        } else if (!active && pinned()) {
            try { stopLockTask(); } catch (Exception ignored) { }
        }
    }

    void allowLeave(long ms) { allowLeaveUntil = SystemClock.elapsedRealtime() + ms; }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        web = new WebView(this);
        web.setBackgroundColor(0xFF0A1222);
        setContentView(web);

        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setDatabaseEnabled(true);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setTextZoom(100);
        s.setMediaPlaybackRequiresUserGesture(true);

        final WebViewAssetLoader loader = new WebViewAssetLoader.Builder()
                .addPathHandler("/assets/", new WebViewAssetLoader.AssetsPathHandler(this))
                .build();

        web.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                return loader.shouldInterceptRequest(request.getUrl());
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                Uri u = request.getUrl();
                if ("appassets.androidplatform.net".equals(u.getHost())) return false;
                try { startActivity(new Intent(Intent.ACTION_VIEW, u)); } catch (Exception ignored) { }
                return true;
            }
        });

        web.setWebChromeClient(new WebChromeClient() {
            @Override
            public boolean onShowFileChooser(WebView view, ValueCallback<Uri[]> callback, FileChooserParams params) {
                if (fileCallback != null) fileCallback.onReceiveValue(null);
                fileCallback = callback;
                try {
                    startActivityForResult(params.createIntent(), REQ_FILE);
                } catch (Exception e) {
                    fileCallback = null;
                    return false;
                }
                return true;
            }
        });

        web.addJavascriptInterface(new AppBridge(this), "AndroidApp");

        if (savedInstanceState != null) web.restoreState(savedInstanceState);
        else web.loadUrl(START_URL);
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode == REQ_FILE && fileCallback != null) {
            fileCallback.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(resultCode, data));
            fileCallback = null;
        }
    }

    @Override
    protected void onSaveInstanceState(Bundle outState) {
        super.onSaveInstanceState(outState);
        if (web != null) web.saveState(outState);
    }

    @Override
    protected void onResume() {
        super.onResume();
        resumed = true;
        allowLeaveUntil = 0;
        applyLock();
        if (web != null) web.evaluateJavascript("window.appResume && window.appResume()", null);
    }

    @Override
    protected void onPause() {
        // Ilova fonga o'tishdan oldin natijalarni faylga yozib qo'yamiz
        if (web != null) web.evaluateJavascript("window.appFlush && window.appFlush()", null);
        resumed = false;
        super.onPause();
    }

    @Override
    protected void onStop() {
        super.onStop();
        // Qulf faol bo'lsa va foydalanuvchi ilovadan chiqib ketgan bo'lsa — ilovani qaytaramiz.
        // Ekran o'chganda qaytarilmaydi (uxlash rejimi ishlaydi).
        android.os.PowerManager pm = (android.os.PowerManager) getSystemService(Context.POWER_SERVICE);
        boolean screenOn = pm == null || (Build.VERSION.SDK_INT >= 20 ? pm.isInteractive() : pm.isScreenOn());
        if (screenOn && !isFinishing() && LockManager.isActive(this)
                && SystemClock.elapsedRealtime() > allowLeaveUntil) {
            ui.postDelayed(this::bringBack, 400);
        }
    }

    void bringBack() {
        if (resumed || !LockManager.isActive(this) || SystemClock.elapsedRealtime() <= allowLeaveUntil) return;
        LockManager.open(this, false);
    }

    @Override
    protected void onNewIntent(Intent intent) {
        super.onNewIntent(intent);
        setIntent(intent);
    }

    @Override
    public void onBackPressed() {
        if (web == null) { super.onBackPressed(); return; }
        // JS: true — ilova ichida ortga qaytildi; false — bosh sahifada
        web.evaluateJavascript("(window.appBack && window.appBack()) ? 'yes' : 'no'", value -> {
            if (value != null && value.contains("yes")) return;
            if (strictLocked) return;          // qat'iy rejimda chiqib bo'lmaydi
            finish();
        });
    }

    @Override
    protected void onDestroy() {
        if (web != null) {
            web.removeJavascriptInterface("AndroidApp");
            web.destroy();
        }
        super.onDestroy();
    }

}
