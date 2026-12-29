#!/usr/bin/env python3
"""把 staging 新專案整合進 ai-empire-projects：複製 projects/、index.html 加卡片、重建 worker.js。"""
import json, pathlib, shutil, sys

ROOT = pathlib.Path.home() / "workspace/ai-empire-projects"
STAGING = ROOT / "daily-20261229" / "staging"

# slug, 標題, 作者, 難度class, 難度字, 簡介, keywords
PROJECTS = [
    ("dice-master","骰子大師","ChatGPT","d2","中等","1-6顆、D4-D20多面骰，擲骰動畫、總和與最近10次紀錄。","dice 骰子 chatgpt"),
    ("unit-converter","單位換算","Gemini","d2","中等","長度、重量、溫度三類即時換算，雙向互換與對照表。","unit converter 單位換算 gemini"),
    ("markdown-preview","Markdown 即時預覽","Claude","d3","進階","左寫右看即時預覽，支援標題清單連結程式碼，字數統計與複製HTML。","markdown 預覽 claude"),
    ("tic-tac-toe","井字棋大戰","DeepSeek","d2","中等","對戰電腦AI三種難度，困難模式Minimax最優解，計分與連線高亮。","tic tac toe 井字棋 deepseek"),
    ("lucky-wheel","幸運轉盤","NVIDIA Qwen","d2","中等","可編輯獎項的canvas轉盤，旋轉動畫、結果與歷史紀錄。","lucky wheel 轉盤 抽獎 nvidia qwen"),
    ("cold-jokes","冷笑話產生器","Cloudflare","d1","入門","Cloudflare Workers AI產生的冷笑話，點看答案、下一則（外殼小妹整合）。","joke 冷笑話 cloudflare"),
    ("rock-paper-scissors","石頭剪刀布","Groq","d1","入門","對戰電腦出拳即時判定勝負計分（核心邏輯Groq產出、外殼小妹整合）。","rock paper scissors 石頭剪刀布 groq"),
    ("whack-a-mole","打地鼠","jcode","d2","中等","3x3洞30秒計時打地鼠，三種難度、最高分保存、觸控支援。","whack mole 打地鼠 jcode"),
]

def main():
    only = sys.argv[1:] or None
    index = (ROOT / "index.html").read_text(encoding="utf-8")
    added = []
    # 現有最大編號
    import re
    nums = [int(n) for n in re.findall(r'class="idx">(?:PRJ-)?(\d+)<', index)]
    nxt = max(nums) + 1 if nums else 1
    for slug, title, author, dclass, dlabel, desc, kw in PROJECTS:
        if only and slug not in only:
            continue
        src = STAGING / f"{slug}.html"
        if not src.exists():
            print(f"SKIP {slug}: staging 不存在")
            continue
        if f"/projects/{slug}/" in index:
            print(f"SKIP {slug}: index 已有卡片")
            continue
        shutil.copyfile(src, ROOT / "projects" / f"{slug}.html")
        dots = {"d1": '<i class="on"></i><i></i><i></i>',
                "d2": '<i class="on"></i><i class="on"></i><i></i>',
                "d3": '<i class="on"></i><i class="on"></i><i class="on"></i>'}[dclass]
        card = f'''
    <article class="card" data-keywords="{kw}">
      <span class="idx">{nxt:02d}</span>
      <h3><a href="/projects/{slug}/">{title}</a></h3>
      <div class="meta">
        <span class="tag model">{author}</span>
        <span class="tag diff {dclass}">{dots}<span class="lv">{dlabel}</span></span>
      </div>
      <p class="desc">{desc}</p>
      <a class="open" href="/projects/{slug}/">開啟專案 <span class="arrow">→</span></a>
    </article>
'''
        marker = "\n  </section>\n\n  <!-- ===== 無搜尋結果 ===== -->"
        assert marker in index, "找不到卡片牆結尾標記"
        index = index.replace(marker, card + marker, 1)
        print(f"ADD {slug} #{nxt:02d} by {author}")
        added.append(slug)
        nxt += 1
    (ROOT / "index.html").write_text(index, encoding="utf-8")

    # 重建 worker.js：PAGES 內嵌 index + projects/*.html
    pages = {"/": (ROOT / "index.html").read_text(encoding="utf-8")}
    for f in sorted((ROOT / "projects").glob("*.html")):
        pages[f"/projects/{f.stem}/"] = f.read_text(encoding="utf-8")
    worker = "const PAGES=" + json.dumps(pages, ensure_ascii=False) + """;
export default {async fetch(req){
 let p=new URL(req.url).pathname;
 if(p.length>1&&!p.endsWith('/'))p+='/';
 const html=PAGES[p];
 if(!html)return new Response('not found',{status:404,headers:{"content-type":"text/plain;charset=utf-8"}});
 return new Response(html,{headers:{"content-type":"text/html;charset=utf-8","cache-control":"public,max-age=300"}});
}};
"""
    (ROOT / "worker.js").write_text(worker, encoding="utf-8")
    print("worker.js routes:", ", ".join(pages.keys()))
    print("added:", added)

if __name__ == "__main__":
    main()
