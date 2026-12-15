#!/usr/bin/env python3
# On the ORIGINAL Hydroid source: Epic Online Services' Java side (any game with libEOSSDK.so: Among Us' online
# sign-in) and the device's Android system properties (Unity's SystemInfo.deviceModel, EOS' device identity).
# Ported from our tree (java_layer.c / arm_imports.c), nothing else.
import io, sys
tree = sys.argv[1]
BS = chr(92)


def edit(rel, old, new):
    p = tree + '/' + rel
    s = io.open(p, encoding='utf-8', newline='').read()
    if s.count(old) != 1 and '\r\n' in s:
        old, new = old.replace('\n', '\r\n'), new.replace('\n', '\r\n')
    assert s.count(old) == 1, (rel, s.count(old), old[:70])
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
    print('patched', rel)


EOS = '''// ---- Epic Online Services (com.epicgames.mobile.eossdk.EOSSDK): the SDK's Java side ------------
// (ported) verifyPlatformsOptions must say yes or every sign-in fails (EOS_InvalidParameters: offline only);
// the keychain (the saved login) is a file per key in the game's folder.
static void eos_key_path(const char *key, char *out, size_t n) {
    char dir[300], safe[96];
    size_t o = 0;
    for (const char *p = key ? key : ""; *p && o + 1 < sizeof(safe); p++)
        safe[o++] = (*p >= 'a' && *p <= 'z') || (*p >= 'A' && *p <= 'Z') || (*p >= '0' && *p <= '9') || *p == '_' || *p == '-' ? *p : '_';
    safe[o] = 0;
    mkdir(data_path(dir, sizeof(dir), "eos_keychain"), 0777);
    snprintf(out, n, "%s/%s", dir, safe[0] ? safe : "_");
}
static jvalue eos_keychain_read(jobject s, const jvalue *a) {
    (void)s;
    char path[420];
    eos_key_path(cstr(a[0].l), path, sizeof(path));
    FILE *f = fopen(path, "rb");
    droid_log("java: EOS keychain read: %s", f ? "found" : "nothing saved");
    if (!f) return L(jstr(""));
    static __thread char buf[16384];
    size_t n = fread(buf, 1, sizeof(buf) - 1, f);
    fclose(f);
    buf[n] = 0;
    return L(jstr(buf));
}
static jvalue eos_keychain_write(jobject s, const jvalue *a) {
    (void)s;
    char path[420];
    const char *v = cstr(a[1].l);
    eos_key_path(cstr(a[0].l), path, sizeof(path));
    FILE *f = fopen(path, "wb");
    droid_log("java: EOS keychain write: %s", f ? "saved" : "FAILED");
    if (!f) return Z(JNI_FALSE);
    if (v) fwrite(v, 1, strlen(v), f);
    fclose(f);
    return Z(JNI_TRUE);
}
static jvalue eos_true(jobject s, const jvalue *a) { (void)s; (void)a; return Z(JNI_TRUE); }
static jvalue eos_landscape(jobject s, const jvalue *a) { (void)s; (void)a; return I(droid_game_w >= droid_game_h ? 2 : 1); }
static jvalue eos_os(jobject s, const jvalue *a) { (void)s; (void)a; return L(jstr("11")); }
static jvalue eos_market(jobject s, const jvalue *a) { (void)s; (void)a; return L(jstr("com.android.vending")); }
static jvalue eos_no_tab(jobject s, const jvalue *a) { (void)s; (void)a; droid_log("java: EOS: a web login asked: no browser"); return J(4); }
'''
edit('src/java_layer.c', 'static jvalue language_tag(jobject self, const jvalue *a) {', EOS + 'static jvalue language_tag(jobject self, const jvalue *a) {')
edit('src/java_layer.c', 'static const jmeth methods[] = {\n', '''static const jmeth methods[] = {
    // Epic Online Services' Java side (any game with libEOSSDK.so)
    { "com/epicgames/mobile/eossdk/EOSSDK", "verifyPlatformsOptions", "(Ljava/lang/String;)Z", eos_true },
    { "com/epicgames/mobile/eossdk/EOSSDK", "setUserAgent", "(Ljava/lang/String;)V", answer_void },
    { "com/epicgames/mobile/eossdk/EOSSDK", "getDeviceOrientation", "()I", eos_landscape },
    { "com/epicgames/mobile/eossdk/EOSSDK", "GetOSVersion", "()Ljava/lang/String;", eos_os },
    { "com/epicgames/mobile/eossdk/EOSSDK", "GetSalesMarketIdentifier", "()Ljava/lang/String;", eos_market },
    { "com/epicgames/mobile/eossdk/EOSSDK", "Keychain_ReadValue", "(Ljava/lang/String;)Ljava/lang/String;", eos_keychain_read },
    { "com/epicgames/mobile/eossdk/EOSSDK", "Keychain_WriteValue", "(Ljava/lang/String;Ljava/lang/String;)Z", eos_keychain_write },
    { "com/epicgames/mobile/eossdk/EOSSDK", "PrewarmURL", "(Ljava/lang/String;)J", eos_no_tab },
    { "com/epicgames/mobile/eossdk/EOSSDK", "LaunchURL", "(Ljava/lang/String;)J", eos_no_tab },
''')

edit('src/arm_imports.c', '''static int arm_system_property_get(const char *name, char *value) {
    (void)name;
    value[0] = 0;
    return 0;
}''', '''// (ported) Android's system properties, as a Google Pixel 5 (Android 11): Unity's SystemInfo.deviceModel
// and EOS' device identity are built from them (empty: Among Us' guest account was refused).
static int arm_system_property_get(const char *name, char *value) {
    static const struct { const char *name, *value; } props[] = {
        { "ro.product.model", "Pixel 5" }, { "ro.product.manufacturer", "Google" }, { "ro.product.brand", "google" },
        { "ro.product.device", "redfin" }, { "ro.product.name", "redfin" }, { "ro.product.board", "redfin" },
        { "ro.hardware", "redfin" }, { "ro.board.platform", "lito" },
        { "ro.build.version.sdk", "30" }, { "ro.build.version.release", "11" }, { "ro.build.version.codename", "REL" },
        { "ro.build.version.incremental", "7241651" }, { "ro.build.version.security_patch", "2021-09-05" },
        { "ro.build.id", "RP1A.201005.004" }, { "ro.build.display.id", "RP1A.201005.004" }, { "ro.build.type", "user" },
        { "ro.build.tags", "release-keys" },
        { "ro.build.fingerprint", "google/redfin/redfin:11/RP1A.201005.004/7241651:user/release-keys" },
        { "ro.product.cpu.abi", "arm64-v8a" }, { "ro.product.cpu.abilist", "arm64-v8a" }, { "ro.product.cpu.abilist64", "arm64-v8a" },
        { "ro.product.locale", "en-US" }, { "persist.sys.locale", "en-US" }, { "ro.opengles.version", "196610" },
    };
    for (size_t i = 0; name && i < sizeof(props) / sizeof(props[0]); i++)
        if (!strcmp(name, props[i].name)) {
            snprintf(value, 92, "%s", props[i].value);
            return (int)strlen(value);
        }
    value[0] = 0;
    return 0;
}''')
