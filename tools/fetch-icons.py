"""Vendor brand SVG icons locally so the site issues no third-party requests.

Source: Simple Icons (https://simpleicons.org, CC0 1.0) served by cdn.simpleicons.org.
Run once; the HTML then points at assets/icons/<slug>-<hex>.svg.
Local only — not part of the published bundle.
"""
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "icons"

ICONS = {
    # languages
    "rust": "DEA584", "c": "A8B9CC", "cplusplus": "00599C", "csharp": "512BD4",
    "python": "3776AB", "javascript": "F7DF1E", "typescript": "3178C6",
    "openjdk": "ED8B00", "kotlin": "7F52FF", "swift": "F05138", "go": "00ADD8",
    "php": "777BB4", "lua": "2C2D72", "dart": "0175C2", "ruby": "CC342D",
    "zig": "F7A41D", "godotengine": "478CBF", "html5": "E34F26", "css": "1572B6",
    "gnubash": "4EAA25", "powershell": "5391FE", "webassembly": "654FF0",
    # web & frontend
    "react": "61DAFB", "nextdotjs": "FFFFFF", "vuedotjs": "4FC08D",
    "nuxt": "00DC82", "angular": "DD0031", "svelte": "FF3E00", "astro": "BC52EE",
    "tailwindcss": "06B6D4", "threedotjs": "FFFFFF", "webgl": "990000",
    "webgpu": "005A9C", "vite": "646CFF",
    # backend & distributed
    "nodedotjs": "5FA04E", "bun": "FBF0DF", "deno": "FFFFFF", "fastapi": "009688",
    "django": "092E20", "flask": "FFFFFF", "nestjs": "E0234E", "express": "FFFFFF",
    "spring": "6DB33F", "dotnet": "512BD4", "graphql": "E10098",
    "socketdotio": "FFFFFF", "auth0": "EB542C", "keycloak": "00B199",
    "swagger": "6BA9D0", "rabbitmq": "FF6600", "apachekafka": "231F20",
    # desktop & native
    "tauri": "FFC131", "electron": "47848F", "qt": "41CD52", "gtk": "FFFFFF",
    "windows11": "0078D4", "flutter": "02569B", "android": "3DDC84",
    "apple": "FFFFFF", "jetpackcompose": "4285F4", "cmake": "064F8C",
    # games & engines
    "unrealengine": "FFFFFF", "unity": "FFFFFF", "cryengine": "FFFFFF",
    "bevy": "FFFFFF", "gamemaker": "FFFFFF", "defold": "FFFFFF",
    "cocos": "FFFFFF", "roblox": "FFFFFF", "steam": "9B7CFF",
    "minecraft": "62B47A", "fabric": "FFFFFF",
    # graphics & 3d
    "blender": "EA7600", "autodeskmaya": "37A5CC", "houdini": "FF4713",
    "opengl": "5586A4", "vulkan": "A41E22", "ffmpeg": "007808",
    "unrealengine": "FFFFFF", "adobephotoshop": "31A8FF",
    # data
    "postgresql": "4169E1", "mysql": "4479A1", "mariadb": "003545",
    "sqlite": "003B57", "mongodb": "47A248", "redis": "DC382D",
    "supabase": "3FCF8E", "firebase": "DD2C00", "elasticsearch": "005571",
    "clickhouse": "FFD700", "prisma": "2D3748",
    # ai & automation
    "openai": "FFFFFF", "ollama": "FFFFFF", "huggingface": "FFFFFF",
    "pytorch": "EE4C2C", "tensorflow": "FF6F00", "opencv": "5C3EE8",
    "n8n": "EA4B71",
    # infra & devops
    "linux": "FCC624", "docker": "2496ED", "kubernetes": "326CE5",
    "nginx": "009639", "caddy": "22B638", "cloudflare": "F38020",
    "cloudflareworkers": "F38020", "amazonaws": "FF9900",
    "microsoftazure": "0078FF", "googlecloud": "4285F4", "terraform": "7B42BC",
    "ansible": "EE0000", "git": "F05032", "githubactions": "2088FF",
    "grafana": "F46800", "prometheus": "E6522C", "vercel": "9B7CFF",
    # security & quality
    "owasp": "9B7CFF", "playwright": "2EAD33", "selenium": "CFDA54",
    "openssl": "7A4A23", "hackthebox": "9B7CFF", "wireshark": "1679A7",
    "burpsuite": "FF6633",
    # socials
    "github": "FFFFFF", "reddit": "FFFFFF", "x": "FFFFFF",
    "instagram": "FFFFFF", "discord": "5865F2", "telegram": "FFFFFF",
}


def fetch(slug: str, color: str) -> str | None:
    url = f"https://cdn.simpleicons.org/{slug}/{color}"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) portfolio-icon-vendor/1.0",
            "Accept": "image/svg+xml,*/*",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            svg = r.read().decode("utf-8")
    except Exception as exc:  # noqa: BLE001 - report and continue
        print(f"skip {slug}: {exc}")
        return None
    svg = re.sub(r">\s+<", "><", svg).strip()
    return svg


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    manifest: dict[str, str] = {}
    failed: list[str] = []
    for slug, color in ICONS.items():
        svg = fetch(slug, color)
        if not svg:
            failed.append(slug)
            continue
        name = f"{slug}-{color.lower()}.svg"
        (OUT / name).write_text(svg, encoding="utf-8")
        manifest[slug] = f"assets/icons/{name}"
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, indent=1, sort_keys=True), encoding="utf-8"
    )
    total = sum((OUT / p.split("/")[-1]).stat().st_size for p in manifest.values())
    print(f"icons: {len(manifest)}  failed: {len(failed)}  total_bytes: {total}")
    print("failed:", ", ".join(failed) if failed else "-")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
