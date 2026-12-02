"""Build the GitHub Pages index.html from the artifact source (a page fragment) by adding a full document head + PWA tags."""
import sys
src = open(sys.argv[1], encoding="utf-8").read()
head = '''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#26282b">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="GMS">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="icon" type="image/png" href="icon-192.png">
'''
src = src.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
i = src.index('</style>') + len('</style>')
extra_css = '''
<style>
/* standalone (home-screen) app: respect the notch / home indicator, no double-tap zoom */
body { padding: max(16px, env(safe-area-inset-top)) max(16px, env(safe-area-inset-right)) max(16px, env(safe-area-inset-bottom)) max(16px, env(safe-area-inset-left)); }
button, canvas { touch-action: manipulation; }
</style>
</head>
<body>
'''
out = head + src[:i] + extra_css + src[i:] + '''
<script>
if ("serviceWorker" in navigator) { window.addEventListener("load", function () { navigator.serviceWorker.register("sw.js").catch(function () {}); }); }
</script>
</body>
</html>
'''
open(sys.argv[2], "w", encoding="utf-8").write(out)
