#!/usr/bin/env python3
"""
月鹿配图 B 档生图脚本（GPT-Image-2 API，支持图生图锁角色）

用法：
  文生图：
    python3 gen_illust.py --prompt-file /tmp/p1.txt --out 01-主题.png
  图生图（垫底锁角色，传一张满意的月鹿图）：
    python3 gen_illust.py --prompt-file /tmp/p1.txt --out 01-主题.png --ref /path/to/月鹿.png
  也可直接 --prompt "..." 传提示词

模型锁定 gpt-image-2 —— 实测只有它中文渲染基本准确，换其他模型中文会大量出错。
key 从同目录上级的 config.env 读 IMAGE_API_KEY；没有则报错提示先配置。
"""
import argparse, subprocess, json, os, sys, base64

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = os.path.join(SKILL_DIR, "config.env")

# ---- 默认配置（hfsyapi 中转站，实测可用）----
DEFAULT_EP = "https://www.hfsyapi.cn/v1/images/generations"
MODEL = "gpt-image-2"          # ★ 锁定，勿改
SIZE_16_9 = "1280x720"


def load_config():
    cfg = {}
    if os.path.exists(CONFIG):
        for line in open(CONFIG):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                cfg[k.strip()] = v.strip().strip('"').strip("'")
    return cfg


def upload_to_imgbed(path):
    """本地图传 tmpfiles 拿直链（GPT-Image-2 图生图要 URL，不收 base64）。"""
    r = subprocess.run(["curl", "-s", "-F", f"file=@{path}",
                        "https://tmpfiles.org/api/v1/upload"],
                       capture_output=True, text=True)
    try:
        url = json.loads(r.stdout)["data"]["url"]      # 形如 https://tmpfiles.org/xxxx/a.png
        # 转直链：域名后加 /dl/
        return url.replace("tmpfiles.org/", "tmpfiles.org/dl/")
    except Exception:
        print("✗ 参考图上传失败：", r.stdout[:200])
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt")
    ap.add_argument("--prompt-file")
    ap.add_argument("--out", required=True)
    ap.add_argument("--ref", help="参考图本地路径（图生图锁角色）")
    ap.add_argument("--size", default=SIZE_16_9)
    args = ap.parse_args()

    cfg = load_config()
    key = cfg.get("IMAGE_API_KEY") or os.environ.get("IMAGE_API_KEY")
    if not key:
        print("✗ 未找到 IMAGE_API_KEY。请在 " + CONFIG + " 写入：IMAGE_API_KEY=你的key")
        sys.exit(2)
    ep = cfg.get("IMAGE_API_ENDPOINT", DEFAULT_EP)

    prompt = args.prompt or (open(args.prompt_file).read() if args.prompt_file else None)
    if not prompt:
        print("✗ 需要 --prompt 或 --prompt-file"); sys.exit(2)

    payload = {"model": MODEL, "prompt": prompt, "size": args.size,
               "n": 1, "response_format": "b64_data"}

    if args.ref:
        ref_url = upload_to_imgbed(args.ref)
        if ref_url:
            payload["reference_images"] = [ref_url]      # 图生图
            print(f"  图生图参考图: {ref_url}")

    pf = "/tmp/_yuelu_payload.json"
    open(pf, "w").write(json.dumps(payload))
    print(f"生成中（model={MODEL}）...", flush=True)
    r = subprocess.run(["curl", "-s", "--max-time", "300", ep,
                        "-H", "Content-Type: application/json",
                        "-H", f"Authorization: Bearer {key}",
                        "--data-binary", "@" + pf],
                       capture_output=True, text=True)
    try:
        data = json.loads(r.stdout)
        item = data["data"][0]
    except Exception:
        print("✗ 返回异常：", r.stdout[:400]); sys.exit(1)

    # 中转站 b64_data 实际可能回 url 或 base64，都兼容
    val = item.get("b64_data") or item.get("b64_json") or item.get("url")
    if isinstance(val, str) and val.startswith("http"):
        subprocess.run(["curl", "-s", "--max-time", "120", "-o", args.out, val])
    else:
        open(args.out, "wb").write(base64.b64decode(val))

    sz = os.path.getsize(args.out) if os.path.exists(args.out) else 0
    if sz > 10000:
        print(f"✓ 已保存 {args.out} ({sz} bytes)")
        print("  ⚠️ 记得逐字校对中文标注（见 qa-checklist 中文校字关）")
    else:
        print(f"✗ 保存失败 ({sz} bytes)"); sys.exit(1)


if __name__ == "__main__":
    main()
