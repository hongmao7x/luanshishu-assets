#!/usr/bin/env python3
"""批量生成乱世书游戏素材 SVG → PNG"""
import subprocess, os

ASSETS = os.path.dirname(os.path.abspath(__file__))

def save_and_convert(name, svg, w=400, h=300):
    svg_path = os.path.join(ASSETS, f"{name}.svg")
    png_path = os.path.join(ASSETS, f"{name}.png")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg)
    subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h), svg_path, "-o", png_path], check=True)
    print(f"  ✅ {name}.png ({w}x{h})")

# ==================== 武将品质卡框 ====================

def gen_rarity_card(rarity, color, emoji, w=200, h=260):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="bg_{rarity}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:{color};stop-opacity:0.15"/>
      <stop offset="100%" style="stop-color:{color};stop-opacity:0.05"/>
    </linearGradient>
    <filter id="shadow_{rarity}">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="{color}" flood-opacity="0.4"/>
    </filter>
  </defs>
  <rect x="4" y="4" width="{w-8}" height="{h-8}" rx="12" ry="12" fill="url(#bg_{rarity})" stroke="{color}" stroke-width="3" filter="url(#shadow_{rarity})"/>
  <rect x="12" y="12" width="{w-24}" height="60" rx="8" fill="{color}" opacity="0.15"/>
  <text x="{w//2}" y="50" text-anchor="middle" font-family="sans-serif" font-size="28" font-weight="bold" fill="{color}">{emoji} {rarity}</text>
  <line x1="20" y1="80" x2="{w-20}" y2="80" stroke="{color}" stroke-width="1" opacity="0.3"/>
  <rect x="20" y="95" width="{w-40}" height="16" rx="8" fill="{color}" opacity="0.1"/>
  <text x="30" y="108" font-family="sans-serif" font-size="11" fill="#666">⚔️ 攻击</text>
  <rect x="20" y="120" width="{w-40}" height="16" rx="8" fill="{color}" opacity="0.1"/>
  <text x="30" y="133" font-family="sans-serif" font-size="11" fill="#666">🛡️ 防御</text>
  <rect x="20" y="145" width="{w-40}" height="16" rx="8" fill="{color}" opacity="0.1"/>
  <text x="30" y="158" font-family="sans-serif" font-size="11" fill="#666">🧠 智力</text>
  <rect x="20" y="175" width="{w-40}" height="40" rx="6" fill="{color}" opacity="0.08"/>
  <text x="{w//2}" y="195" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#888">✨ 技能</text>
  <text x="{w//2}" y="210" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#aaa">技能描述</text>
  <text x="{w//2}" y="{h-12}" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#ccc">乱世书 · 武将卡</text>
</svg>'''

# ==================== 城池等级徽章 ====================

def gen_city_badge(level, w=180, h=180):
    colors = {1:"#8B8B8B", 2:"#4A90D9", 3:"#9B59B6", 4:"#E67E22", 5:"#E74C3C", 6:"#F1C40F", 7:"#2ECC71"}
    c = colors.get(level, "#95A5A6")
    stars = "⭐" * min(level, 7)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <radialGradient id="glow_{level}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" style="stop-color:{c};stop-opacity:0.3"/>
      <stop offset="100%" style="stop-color:{c};stop-opacity:0.05"/>
    </radialGradient>
  </defs>
  <circle cx="{w//2}" cy="{h//2}" r="{min(w,h)//2-8}" fill="url(#glow_{level})" stroke="{c}" stroke-width="3"/>
  <circle cx="{w//2}" cy="{h//2}" r="{min(w,h)//2-20}" fill="none" stroke="{c}" stroke-width="1" stroke-dasharray="4,4" opacity="0.5"/>
  <text x="{w//2}" y="{h//2-15}" text-anchor="middle" font-family="sans-serif" font-size="40" fill="{c}">🏯</text>
  <text x="{w//2}" y="{h//2+20}" text-anchor="middle" font-family="sans-serif" font-size="22" font-weight="bold" fill="{c}">Lv.{level}</text>
  <text x="{w//2}" y="{h//2+42}" text-anchor="middle" font-family="sans-serif" font-size="12" fill="{c}">{stars}</text>
</svg>'''

# ==================== 战斗场景 ====================

def gen_battle_scene(result, w=600, h=200):
    scenes = {
        "大胜": {"bg":"#1a1a2e", "accent":"#FFD700", "emoji":"⚔️🎉", "banner":"大胜"},
        "惨胜": {"bg":"#1a1a2e", "accent":"#FF8C00", "emoji":"⚔️😅", "banner":"惨胜"},
        "惨败": {"bg":"#1a1a2e", "accent":"#8B0000", "emoji":"⚔️😢", "banner":"惨败"},
        "大败": {"bg":"#0d0d0d", "accent":"#4a0000", "emoji":"⚔️💀", "banner":"大败"},
    }
    s = scenes.get(result, scenes["惨胜"])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <rect width="{w}" height="{h}" fill="{s['bg']}" rx="8"/>
  <line x1="0" y1="{h-2}" x2="{w}" y2="{h-2}" stroke="{s['accent']}" stroke-width="3"/>
  <text x="{w//2}" y="{h//2-10}" text-anchor="middle" font-family="sans-serif" font-size="48">{s['emoji']}</text>
  <text x="{w//2}" y="{h//2+30}" text-anchor="middle" font-family="sans-serif" font-size="24" font-weight="bold" fill="{s['accent']}">{s['banner']}</text>
  <text x="20" y="30" font-family="sans-serif" font-size="14" fill="#666">⚔️ 战场</text>
  <text x="{w-20}" y="30" text-anchor="end" font-family="sans-serif" font-size="14" fill="#666">乱世书</text>
</svg>'''

# ==================== UI 元素 ====================

def gen_divider(w=600, h=20, style="line"):
    if style == "line":
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <line x1="20" y1="{h//2}" x2="{w-20}" y2="{h//2}" stroke="#ddd" stroke-width="1"/>
  <circle cx="{w//2}" cy="{h//2}" r="3" fill="#ccc"/>
</svg>'''
    else:
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <line x1="20" y1="{h//2}" x2="{w//2-30}" y2="{h//2}" stroke="#ddd" stroke-width="1"/>
  <text x="{w//2}" y="{h//2+4}" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#bbb">⚔️</text>
  <line x1="{w//2+30}" y1="{h//2}" x2="{w-20}" y2="{h//2}" stroke="#ddd" stroke-width="1"/>
</svg>'''

def gen_help_banner(w=600, h=120):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="help_bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#1a1a2e;stop-opacity:1"/>
      <stop offset="100%" style="stop-color:#16213e;stop-opacity:1"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" fill="url(#help_bg)" rx="10"/>
  <text x="{w//2}" y="45" text-anchor="middle" font-family="sans-serif" font-size="32" fill="#e94560">📖 乱世书</text>
  <text x="{w//2}" y="75" text-anchor="middle" font-family="sans-serif" font-size="16" fill="#aaa">指 令 手 册</text>
  <text x="{w//2}" y="100" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#666">群聊策略文游 · 基于 QQ 机器人 v2 API</text>
  <line x1="50" y1="{h-5}" x2="{w-50}" y2="{h-5}" stroke="#e94560" stroke-width="2" opacity="0.5"/>
</svg>'''

def gen_resource_panel(w=500, h=100):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <rect width="{w}" height="{h}" fill="#fafafa" rx="8" stroke="#eee" stroke-width="1"/>
  <rect x="15" y="15" width="140" height="70" rx="6" fill="#fff3e0" stroke="#FFB74D" stroke-width="1"/>
  <text x="85" y="42" text-anchor="middle" font-family="sans-serif" font-size="20">💰</text>
  <text x="85" y="65" text-anchor="middle" font-family="sans-serif" font-size="12" fill="#E65100">银两</text>
  <rect x="180" y="15" width="140" height="70" rx="6" fill="#f1f8e9" stroke="#8BC34A" stroke-width="1"/>
  <text x="250" y="42" text-anchor="middle" font-family="sans-serif" font-size="20">🌾</text>
  <text x="250" y="65" text-anchor="middle" font-family="sans-serif" font-size="12" fill="#33691E">粮草</text>
  <rect x="345" y="15" width="140" height="70" rx="6" fill="#fce4ec" stroke="#E57373" stroke-width="1"/>
  <text x="415" y="42" text-anchor="middle" font-family="sans-serif" font-size="20">⚔️</text>
  <text x="415" y="65" text-anchor="middle" font-family="sans-serif" font-size="12" fill="#B71C1C">兵力</text>
</svg>'''

def gen_signin_banner(w=500, h=80):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="signin_bg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#667eea;stop-opacity:1"/>
      <stop offset="100%" style="stop-color:#764ba2;stop-opacity:1"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" fill="url(#signin_bg)" rx="8"/>
  <text x="{w//2}" y="35" text-anchor="middle" font-family="sans-serif" font-size="24" fill="white">📅 每日签到</text>
  <text x="{w//2}" y="60" text-anchor="middle" font-family="sans-serif" font-size="12" fill="rgba(255,255,255,0.7)">坚持签到获得额外奖励</text>
</svg>'''

# ==================== 资源图标 ====================

def gen_icon(name, emoji, color, w=80, h=80):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <circle cx="{w//2}" cy="{h//2}" r="{min(w,h)//2-4}" fill="{color}" opacity="0.15" stroke="{color}" stroke-width="2"/>
  <text x="{w//2}" y="{h//2+12}" text-anchor="middle" font-family="sans-serif" font-size="32">{emoji}</text>
</svg>'''

# ==================== 地图瓦片 ====================

def gen_map_tile(terrain, w=120, h=120):
    tiles = {
        "平原": {"bg":"#90EE90", "emoji":"🌿", "text":"平原"},
        "山地": {"bg":"#8B7355", "emoji":"⛰️", "text":"山地"},
        "河流": {"bg":"#87CEEB", "emoji":"🌊", "text":"河流"},
        "森林": {"bg":"#228B22", "emoji":"🌲", "text":"森林"},
        "城池": {"bg":"#DEB887", "emoji":"🏯", "text":"城池"},
        "沙漠": {"bg":"#F4A460", "emoji":"🏜️", "text":"沙漠"},
    }
    t = tiles.get(terrain, tiles["平原"])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <rect width="{w}" height="{h}" fill="{t['bg']}" rx="4" stroke="#00000020" stroke-width="1"/>
  <text x="{w//2}" y="{h//2}" text-anchor="middle" font-family="sans-serif" font-size="36">{t['emoji']}</text>
  <text x="{w//2}" y="{h-8}" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#333">{t['text']}</text>
</svg>'''

# ==================== 排行榜徽章 ====================

def gen_rank_badge(rank, w=60, h=60):
    medals = {1:("#FFD700","🥇"), 2:("#C0C0C0","🥈"), 3:("#CD7F32","🥉")}
    if rank in medals:
        c, e = medals[rank]
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <circle cx="{w//2}" cy="{h//2}" r="{min(w,h)//2-3}" fill="{c}" opacity="0.2" stroke="{c}" stroke-width="2"/>
  <text x="{w//2}" y="{h//2+10}" text-anchor="middle" font-family="sans-serif" font-size="28">{e}</text>
</svg>'''
    else:
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <circle cx="{w//2}" cy="{h//2}" r="{min(w,h)//2-3}" fill="#f0f0f0" stroke="#ddd" stroke-width="1"/>
  <text x="{w//2}" y="{h//2+6}" text-anchor="middle" font-family="sans-serif" font-size="16" fill="#999">{rank}</text>
</svg>'''

# ==================== 科技树节点 ====================

def gen_tech_node(tech, level, w=160, h=80):
    icons = {"农业":"🌱", "军事":"⚔️", "经济":"💼"}
    colors = {"农业":"#4CAF50", "军事":"#F44336", "经济":"#FF9800"}
    e = icons.get(tech, "🔬")
    c = colors.get(tech, "#2196F3")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <rect width="{w}" height="{h}" fill="white" rx="8" stroke="{c}" stroke-width="2"/>
  <text x="30" y="{h//2+8}" text-anchor="middle" font-family="sans-serif" font-size="28">{e}</text>
  <text x="65" y="30" font-family="sans-serif" font-size="14" font-weight="bold" fill="{c}">{tech}</text>
  <text x="65" y="52" font-family="sans-serif" font-size="12" fill="#666">Lv.{level}</text>
  <rect x="65" y="58" width="80" height="6" rx="3" fill="#eee"/>
  <rect x="65" y="58" width="{min(level*16, 80)}" height="6" rx="3" fill="{c}" opacity="0.7"/>
</svg>'''

# ==================== 联盟徽章 ====================

def gen_alliance_badge(name, level, w=200, h=120):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="alli_bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#0f0c29;stop-opacity:1"/>
      <stop offset="50%" style="stop-color:#302b63;stop-opacity:1"/>
      <stop offset="100%" style="stop-color:#24243e;stop-opacity:1"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" fill="url(#alli_bg)" rx="10"/>
  <text x="{w//2}" y="40" text-anchor="middle" font-family="sans-serif" font-size="24" fill="#FFD700">🏛️</text>
  <text x="{w//2}" y="65" text-anchor="middle" font-family="sans-serif" font-size="16" font-weight="bold" fill="white">{name}</text>
  <text x="{w//2}" y="88" text-anchor="middle" font-family="sans-serif" font-size="12" fill="#aaa">等级 {level}</text>
  <line x1="30" y1="{h-10}" x2="{w-30}" y2="{h-10}" stroke="#FFD700" stroke-width="1" opacity="0.4"/>
</svg>'''

# ==================== 生成全部 ====================

print("🎨 开始生成乱世书素材...\n")

print("📦 武将品质卡...")
for rarity, color, emoji in [("普通","#8B8B8B","⬜"),("精良","#4CAF50","🟩"),("稀有","#2196F3","🟦"),("传说","#FFD700","🟨")]:
    save_and_convert(f"generals/card_{rarity}", gen_rarity_card(rarity, color, emoji), 200, 260)

print("🏯 城池徽章...")
for lv in range(1, 8):
    save_and_convert(f"cities/badge_lv{lv}", gen_city_badge(lv), 180, 180)

print("⚔️ 战斗场景...")
for result in ["大胜","惨胜","惨败","大败"]:
    save_and_convert(f"battle/scene_{result}", gen_battle_scene(result), 600, 200)

print("🎯 UI 元素...")
save_and_convert("ui/divider_line", gen_divider(600, 20, "line"), 600, 20)
save_and_convert("ui/divider_sword", gen_divider(600, 20, "sword"), 600, 20)
save_and_convert("ui/help_banner", gen_help_banner(600, 120), 600, 120)
save_and_convert("ui/resource_panel", gen_resource_panel(500, 100), 500, 100)
save_and_convert("ui/signin_banner", gen_signin_banner(500, 80), 500, 80)

print("🏷️ 资源图标...")
for name, emoji, color in [("silver","💰","#FFB74D"),("grain","🌾","#8BC34A"),("troops","⚔️","#E57373"),("reputation","⭐","#FFC107")]:
    save_and_convert(f"icons/{name}", gen_icon(name, emoji, color), 80, 80)

print("🗺️ 地图瓦片...")
for terrain in ["平原","山地","河流","森林","城池","沙漠"]:
    save_and_convert(f"map/tile_{terrain}", gen_map_tile(terrain), 120, 120)

print("🏅 排行徽章...")
for rank in range(1, 11):
    save_and_convert(f"ui/rank_{rank}", gen_rank_badge(rank), 60, 60)

print("🔬 科技节点...")
for tech, level in [("农业",1),("军事",1),("经济",1)]:
    save_and_convert(f"ui/tech_{tech}", gen_tech_node(tech, level), 160, 80)

print("🏛️ 联盟徽章...")
save_and_convert("ui/alliance_badge", gen_alliance_badge("联盟", 1), 200, 120)

# 清理 SVG 文件
print("\n🧹 清理 SVG 源文件...")
for root, dirs, files in os.walk(ASSETS):
    for f in files:
        if f.endswith(".svg") and f != "gen_svgs.py":
            os.remove(os.path.join(root, f))

print("\n✅ 全部素材生成完成！")
