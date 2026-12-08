#!/usr/bin/env python3
"""向德信导航添加自定义地图标注（名称 + 坐标）。

用法：
    python3 add_marker.py "名称" 经度 纬度 [图标] [印尼语名称] [备注]

示例：
    python3 add_marker.py "我的仓库" 122.1780 -2.8350
    python3 add_marker.py "南门" 122.1790 -2.8360 gate "Pintu Selatan" "厂区南门"
    python3 add_marker.py "临时停车场" 122.1800 -2.8340 parking

图标可选值：pin(默认) / gate(门) / parking(停车场) / warning(警告) / info(信息)

注意：
- 名称以"路"结尾且 icon=pin 时，会被当作道路名称标注，贴附到最近的道路上
- 其他情况作为独立图标标注显示
- searchable=true 表示可被搜索到
- 修改后需重新提交推送到 GitHub 才会在线上生效
"""
import json, sys, uuid, os

SNAPSHOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "api", "ops", "snapshot")
VALID_ICONS = ("pin", "gate", "parking", "warning", "info")


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(1)

    zh = sys.argv[1]
    try:
        lng, lat = float(sys.argv[2]), float(sys.argv[3])
    except ValueError:
        print("错误：经纬度必须是数字")
        sys.exit(1)
    icon = sys.argv[4] if len(sys.argv) > 4 else "pin"
    idn = sys.argv[5] if len(sys.argv) > 5 else ""
    note = sys.argv[6] if len(sys.argv) > 6 else ""

    if icon not in VALID_ICONS:
        print(f"错误：icon 必须是 {VALID_ICONS} 之一")
        sys.exit(1)
    if not (-180 <= lng <= 180 and -90 <= lat <= 90):
        print("错误：经纬度超出范围")
        sys.exit(1)

    with open(SNAPSHOT, encoding="utf-8") as f:
        data = json.load(f)

    marker = {
        "id": "m_" + str(uuid.uuid4()),
        "zh": zh,
        "idn": idn,
        "lng": lng,
        "lat": lat,
        "icon": icon,
        "note": note,
        "searchable": True,
    }
    data["markers"].append(marker)
    data["version"] = data.get("version", 0) + 1  # 递增版本号，便于客户端刷新

    with open(SNAPSHOT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    kind = "道路名称标注" if (icon == "pin" and zh.endswith("路")) else "图标标注"
    print(f"已添加 {kind}：{zh} ({lng}, {lat})")
    print(f"  ID: {marker['id']}")
    print(f"  当前标注总数: {len(data['markers'])}")
    print("\n下一步：")
    print("  cd /workspace/dexin-map")
    print("  git add -A && git commit -m '添加标注' && git push")


if __name__ == "__main__":
    main()
