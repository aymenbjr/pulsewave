package com.pulsewave.app;

import android.Manifest;
import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.graphics.Color;
import android.media.audiofx.Visualizer;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.util.Base64;
import android.view.View;
import android.view.Window;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.view.WindowManager;
import android.webkit.GeolocationPermissions;
import android.webkit.PermissionRequest;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import androidx.webkit.JavaScriptReplyProxy;
import androidx.webkit.WebViewAssetLoader;
import androidx.webkit.WebViewCompat;
import androidx.webkit.WebViewFeature;

import java.util.HashSet;
import java.util.Set;

/**
 * Pulsewave for Android: the web app full screen, plus what a web page can't do on a phone:
 * reading the phone's own sound output (Spotify, YouTube, anything playing) so the visuals follow it.
 *
 * The page talks to this activity through one message channel ("PulsewaveAndroid") that is only given to
 * Pulsewave's own addresses; nothing else loaded in the app can reach it.
 */
public class MainActivity extends Activity {
    static final String HOME = "https://aymenbjr.github.io/pulsewave/";
    static final String SITE_HOST = "aymenbjr.github.io";
    static final String ASSET_HOST = "appassets.androidplatform.net";
    static final String ASSET_ORIGIN = "https://" + ASSET_HOST;
    static final String OFFLINE = ASSET_ORIGIN + "/assets/index.html";       // the copy inside the app, for when there's no connection

    static final int REQ_AUDIO_WEB = 1, REQ_AUDIO_PHONE = 2, REQ_LOCATION = 3, REQ_FILES = 4;

    private WebView web;
    private WebViewAssetLoader assets;
    private Visualizer visualizer;
    private JavaScriptReplyProxy reply;
    private PermissionRequest pendingWebPermission;
    private ValueCallback<Uri[]> fileCallback;
    private GeolocationPermissions.Callback geoCallback;
    private String geoOrigin;
    private boolean triedOffline;

    @Override
    protected void onCreate(Bundle saved) {
        super.onCreate(saved);
        Window w = getWindow();
        w.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);          // a visualizer shouldn't let the screen sleep
        w.setStatusBarColor(Color.parseColor("#05010d"));
        w.setNavigationBarColor(Color.parseColor("#05010d"));

        web = new WebView(this);
        web.setBackgroundColor(Color.parseColor("#05010d"));
        setContentView(web);
        immersive();

        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);                                       // settings, favourites and the Spotify sign-in are kept here
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(true);                                      // audio files picked from the phone
        s.setGeolocationEnabled(true);
        s.setSupportMultipleWindows(false);
        s.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        s.setUserAgentString(s.getUserAgentString() + " PulsewaveAndroid/1.0");

        assets = new WebViewAssetLoader.Builder()
                .addPathHandler("/assets/", new WebViewAssetLoader.AssetsPathHandler(this))
                .build();

        if (WebViewFeature.isFeatureSupported(WebViewFeature.WEB_MESSAGE_LISTENER)) {
            Set<String> origins = new HashSet<>();
            origins.add("https://" + SITE_HOST);
            origins.add(ASSET_ORIGIN);
            WebViewCompat.addWebMessageListener(web, "PulsewaveAndroid", origins, (view, message, origin, isMainFrame, proxy) -> {
                if (!isMainFrame) return;                                   // never from an embedded player
                reply = proxy;
                String m = message.getData();
                if ("phone:start".equals(m)) startPhoneSound();
                else if ("phone:stop".equals(m)) stopPhoneSound();
            });
        }

        web.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest req) {
                Uri u = req.getUrl();
                String host = u.getHost() == null ? "" : u.getHost();
                if (!"https".equals(u.getScheme())) { openOutside(u); return true; }
                if (host.equals(SITE_HOST) && u.getPath() != null && u.getPath().startsWith("/pulsewave")) return false;
                if (host.equals("accounts.spotify.com")) return false;      // the Spotify sign-in comes back to Pulsewave
                if (host.equals(ASSET_HOST)) return false;
                openOutside(u);                                             // every other link opens in the browser
                return true;
            }

            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest req) {
                return assets.shouldInterceptRequest(req.getUrl());
            }

            @Override
            public void onReceivedError(WebView view, WebResourceRequest req, WebResourceError err) {
                if (req.isForMainFrame() && !triedOffline && req.getUrl().toString().startsWith(HOME)) {
                    triedOffline = true;                                    // no connection: open the copy inside the app
                    view.loadUrl(OFFLINE);
                }
            }
        });

        web.setWebChromeClient(new WebChromeClient() {
            @Override
            public void onPermissionRequest(PermissionRequest request) {
                String host = request.getOrigin() == null ? "" : request.getOrigin().getHost();
                boolean ours = SITE_HOST.equals(host) || ASSET_HOST.equals(host);
                boolean wantsMic = false;
                for (String r : request.getResources()) if (PermissionRequest.RESOURCE_AUDIO_CAPTURE.equals(r)) wantsMic = true;
                if (!ours || !wantsMic) { request.deny(); return; }
                if (has(Manifest.permission.RECORD_AUDIO)) request.grant(new String[]{PermissionRequest.RESOURCE_AUDIO_CAPTURE});
                else { pendingWebPermission = request; requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO}, REQ_AUDIO_WEB); }
            }

            @Override
            public void onGeolocationPermissionsShowPrompt(String origin, GeolocationPermissions.Callback callback) {
                if (has(Manifest.permission.ACCESS_COARSE_LOCATION)) { callback.invoke(origin, true, false); return; }
                geoOrigin = origin; geoCallback = callback;
                requestPermissions(new String[]{Manifest.permission.ACCESS_COARSE_LOCATION}, REQ_LOCATION);
            }

            @Override
            public boolean onShowFileChooser(WebView view, ValueCallback<Uri[]> callback, FileChooserParams params) {
                if (fileCallback != null) fileCallback.onReceiveValue(null);
                fileCallback = callback;
                try { startActivityForResult(params.createIntent(), REQ_FILES); }
                catch (ActivityNotFoundException e) { fileCallback = null; return false; }
                return true;
            }
        });

        if (saved != null) web.restoreState(saved);
        else web.loadUrl(HOME);
    }

    // ---------------------------------------------------------------- the phone's own sound
    // Android's Visualizer on the output mix (session 0) gives short snapshots of whatever the phone is playing.
    // They're sent to the page about 20 times a second, where they feed the same analysis as any other source.
    private void startPhoneSound() {
        if (!has(Manifest.permission.RECORD_AUDIO)) {
            requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO}, REQ_AUDIO_PHONE);
            return;
        }
        stopPhoneSound();
        try {
            visualizer = new Visualizer(0);
            int[] range = Visualizer.getCaptureSizeRange();
            visualizer.setCaptureSize(Math.min(1024, range[1]));
            visualizer.setScalingMode(Visualizer.SCALING_MODE_NORMALIZED);
            visualizer.setDataCaptureListener(new Visualizer.OnDataCaptureListener() {
                @Override public void onWaveFormDataCapture(Visualizer v, byte[] wave, int rate) {
                    send("w:" + Base64.encodeToString(wave, Base64.NO_WRAP));
                }
                @Override public void onFftDataCapture(Visualizer v, byte[] fft, int rate) {}
            }, Visualizer.getMaxCaptureRate(), true, false);
            visualizer.setEnabled(true);
            send("s:ok");
        } catch (Throwable t) {
            stopPhoneSound();
            send("s:error " + t.getClass().getSimpleName());
        }
    }

    private void stopPhoneSound() {
        if (visualizer != null) {
            try { visualizer.setEnabled(false); } catch (Throwable ignored) {}
            visualizer.release();
            visualizer = null;
        }
    }

    private void send(String msg) {
        if (reply == null) return;
        runOnUiThread(() -> { try { reply.postMessage(msg); } catch (Throwable ignored) {} });
    }

    // ---------------------------------------------------------------- permissions, files, links
    private boolean has(String p) { return checkSelfPermission(p) == PackageManager.PERMISSION_GRANTED; }

    @Override
    public void onRequestPermissionsResult(int code, String[] perms, int[] results) {
        boolean ok = results.length > 0 && results[0] == PackageManager.PERMISSION_GRANTED;
        if (code == REQ_AUDIO_WEB && pendingWebPermission != null) {
            if (ok) pendingWebPermission.grant(new String[]{PermissionRequest.RESOURCE_AUDIO_CAPTURE});
            else pendingWebPermission.deny();
            pendingWebPermission = null;
        } else if (code == REQ_AUDIO_PHONE) {
            if (ok) startPhoneSound(); else send("s:denied");
        } else if (code == REQ_LOCATION && geoCallback != null) {
            geoCallback.invoke(geoOrigin, ok, false);
            geoCallback = null;
        }
    }

    @Override
    protected void onActivityResult(int code, int result, Intent data) {
        if (code == REQ_FILES && fileCallback != null) {
            fileCallback.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(result, data));
            fileCallback = null;
            return;
        }
        super.onActivityResult(code, result, data);
    }

    private void openOutside(Uri u) {
        try { startActivity(new Intent(Intent.ACTION_VIEW, u)); } catch (ActivityNotFoundException ignored) {}
    }

    private void immersive() {
        if (Build.VERSION.SDK_INT >= 30) {
            getWindow().setDecorFitsSystemWindows(false);
            WindowInsetsController c = getWindow().getInsetsController();
            if (c != null) {
                c.hide(WindowInsets.Type.systemBars());
                c.setSystemBarsBehavior(WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
            }
        } else {
            getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
                    | View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
                    | View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
        }
    }

    @Override
    public void onWindowFocusChanged(boolean focus) {
        super.onWindowFocusChanged(focus);
        if (focus) immersive();
    }

    @Override
    public void onBackPressed() {
        if (web.canGoBack()) web.goBack();
        else super.onBackPressed();
    }

    @Override
    protected void onSaveInstanceState(Bundle out) {
        super.onSaveInstanceState(out);
        web.saveState(out);
    }

    @Override
    protected void onDestroy() {
        stopPhoneSound();
        web.destroy();
        super.onDestroy();
    }
}
