#!/usr/bin/env python3
# An unknown static ENUM-like constant field (ALL_CAPS name, an object type) answers a non-null object, not null:
# libEOSSDK reads EOSOverlay$BrowserStatus.BEGIN_LOAD & co. at start and gives up on null
# ("[E/EOSSDK] !EOSOverlay_BrowserStatus_BeginLoad" -> "Failed to initialize platform: UnexpectedError").
import io, sys
p = sys.argv[1] + '/src/arm_imports.c'
s = io.open(p, encoding='utf-8', newline='').read()
old = '    if (!strcmp(s->sig, "Ljava/lang/String;") || (constant && !strcmp(s->sig, "Ljava/lang/Object;"))) {'
new = '    if (!strcmp(s->sig, "Ljava/lang/String;") || (constant && s->sig[0] == \'L\')) {'
if s.count(old) != 1:
    old, new = old.replace('\n', '\r\n'), new.replace('\n', '\r\n')
assert s.count(old) == 1, s.count(old)
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
print('patched arm_imports.c (enum constants non-null)')
