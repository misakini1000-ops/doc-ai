#!/usr/bin/env python3
"""
문서AI — 기업 내부 문서를 AI로 즉시 검색하는 데모

사용: python3 doc_ai_demo.py "검색어"
"""
import sys, pickle, re, time
from pathlib import Path

BM25_PATH = Path.home() / ".hermes/home/state/bm25_obsidian_v2.pkl"
TOKEN_RE = re.compile(r"[A-Za-z]+|\d+|[가-힣]+")

def tokenize(text):
    text = (text or "").lower()
    tokens = []
    for m in TOKEN_RE.findall(text):
        if re.match(r"[가-힣]+", m):
            if len(m) <= 2:
                tokens.append(m)
            else:
                tokens.extend(m[i:i+2] for i in range(len(m)-1))
        else:
            tokens.append(m)
    return tokens

def main():
    if len(sys.argv) < 2:
        print("사용: python3 doc_ai_demo.py '검색어'")
        sys.exit(1)
    
    query = sys.argv[1]
    
    # BM25 로드
    t0 = time.time()
    with open(BM25_PATH, "rb") as f:
        data = pickle.load(f)
    bm25, ids, metas = data["bm25"], data["ids"], data["metas"]
    load_t = time.time() - t0
    
    # 검색
    scores = bm25.get_scores(tokenize(query))
    top = sorted(range(len(scores)), key=lambda x: scores[x], reverse=True)[:10]
    
    elapsed = time.time() - t0
    
    print(f"╔══════════════════════════════════════════════╗")
    print(f"║  📄 문서AI — 86,266문서 × 0.1초 검색        ║")
    print(f"╠══════════════════════════════════════════════╣")
    print(f"║  🔍 \"{query[:40]}\"")
    print(f"║  ⚡ {elapsed*1000:.0f}ms · {len(ids):,}문서")
    print(f"╠══════════════════════════════════════════════╣")
    
    for rank, idx in enumerate(top, 1):
        if scores[idx] <= 0:
            break
        m = metas[idx] or {}
        path = m.get("path", "?")
        # 경로 예쁘게
        parts = Path(path).parts
        if len(parts) >= 3:
            short = f".../{'/'.join(parts[-2:])}"
        else:
            short = path
        
        # 카테고리 추출
        cat = ""
        for p in parts:
            if any(emoji in p for emoji in ['💼','📊','🎨','💻','📝','🏗️','🔧']):
                cat = p
                break
        
        bar = "█" * int(min(scores[idx] / 35 * 20, 20))
        print(f"║  {rank:2d}. [{scores[idx]:5.1f}] {bar}")
        print(f"║      {short[:55]}")
    
    print(f"╚══════════════════════════════════════════════╝")

if __name__ == "__main__":
    main()
