"""
乱世书 - 素材资源配置
所有游戏素材的 URL 映射，部署时替换 BASE_URL 为 CDN 地址
"""
import os

# ==================== 素材基地址 ====================
# 本地开发：使用 file:// 或本地 HTTP 服务
# 部署上线：替换为 CDN 地址，如 "https://cdn.example.com/luanshishu"
BASE_URL = os.environ.get("LUANSHISHU_ASSETS_URL", "")

# 获取 assets 目录绝对路径
_ASSETS_DIR = os.path.dirname(os.path.abspath(__file__))


def _url(relative_path: str) -> str:
    """构造素材 URL"""
    if BASE_URL:
        return f"{BASE_URL}/{relative_path}"
    # 本地模式返回绝对路径（用于调试，实际发消息需公网 URL）
    return os.path.join(_ASSETS_DIR, relative_path)


# ==================== 武将品质卡 ====================
GENERAL_CARDS = {
    "普通": _url("generals/card_普通.png"),
    "精良": _url("generals/card_精良.png"),
    "稀有": _url("generals/card_稀有.png"),
    "传说": _url("generals/card_传说.png"),
}

# ==================== 城池等级徽章 ====================
CITY_BADGES = {i: _url(f"cities/badge_lv{i}.png") for i in range(1, 8)}

# ==================== 战斗场景 ====================
BATTLE_SCENES = {
    "大胜": _url("battle/scene_大胜.png"),
    "惨胜": _url("battle/scene_惨胜.png"),
    "惨败": _url("battle/scene_惨败.png"),
    "大败": _url("battle/scene_大败.png"),
}

# ==================== UI 元素 ====================
DIVIDER_LINE = _url("ui/divider_line.png")
DIVIDER_SWORD = _url("ui/divider_sword.png")
HELP_BANNER = _url("ui/help_banner.png")
RESOURCE_PANEL = _url("ui/resource_panel.png")
SIGNIN_BANNER = _url("ui/signin_banner.png")
ALLIANCE_BADGE = _url("ui/alliance_badge.png")

# ==================== 资源图标 ====================
ICON_SILVER = _url("icons/silver.png")
ICON_GRAIN = _url("icons/grain.png")
ICON_TROOPS = _url("icons/troops.png")
ICON_REPUTATION = _url("icons/reputation.png")

# ==================== 地图瓦片 ====================
MAP_TILES = {
    "平原": _url("map/tile_平原.png"),
    "山地": _url("map/tile_山地.png"),
    "河流": _url("map/tile_河流.png"),
    "森林": _url("map/tile_森林.png"),
    "城池": _url("map/tile_城池.png"),
    "沙漠": _url("map/tile_沙漠.png"),
}

# ==================== 排行徽章 ====================
RANK_BADGES = {i: _url(f"ui/rank_{i}.png") for i in range(1, 11)}

# ==================== 科技节点 ====================
TECH_NODES = {
    "农业": _url("ui/tech_农业.png"),
    "军事": _url("ui/tech_军事.png"),
    "经济": _url("ui/tech_经济.png"),
}

# ==================== Markdown 图片引用工具 ====================

def img_tag(url: str, alt: str = "", width: int = 0, height: int = 0) -> str:
    """
    生成 Markdown 图片标签
    QQ 机器人 Markdown 格式: ![alt #width #height](url)
    """
    if not url:
        return ""
    size = ""
    if width and height:
        size = f" #{width}px #{height}px"
    elif width:
        size = f" #{width}px"
    elif height:
        size = f" #{height}px"
    return f"![{alt}{size}]({url})"


def is_remote(url: str) -> bool:
    """判断是否为远程 URL（可用于消息发送）"""
    return url.startswith("http://") or url.startswith("https://")
