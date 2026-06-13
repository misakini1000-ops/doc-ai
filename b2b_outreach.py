#!/usr/bin/env python3
"""
문서AI B2B 아웃리치 — 타겟 기업 리스트 + 이메일 발송
"""
import json, subprocess, sys
from pathlib import Path
from datetime import datetime

ROOT = Path.home() / "SHARED_WORKSPACE/projects/doc-ai"
TARGETS_FILE = ROOT / "targets.json"
SENT_FILE = ROOT / "sent.json"

# 타겟 기업 DB
DEFAULT_TARGETS = [
    {
        "company": "법무법인 태평양",
        "contact": "IT기획팀",
        "email": "",
        "industry": "로펌",
        "pain": "판례·계약서 수만 건, 키워드 검색 안 됨",
        "size": "100인+",
        "source": "리서치 필요",
    },
    {
        "company": "김앤장 법률사무소",
        "contact": "지식관리팀",
        "email": "",
        "industry": "로펌",
        "pain": "변호사별 암묵지, 문서 공유 안 됨",
        "size": "500인+",
        "source": "리서치 필요",
    },
    {
        "company": "삼일회계법인",
        "contact": "IT전략실",
        "email": "",
        "industry": "회계/컨설팅",
        "pain": "감사 문서·체크리스트 분산 저장, 검색 불가",
        "size": "1000인+",
        "source": "리서치 필요",
    },
    {
        "company": "한국딜로이트그룹",
        "contact": "Digital Transformation팀",
        "email": "",
        "industry": "컨설팅",
        "pain": "프로젝트 산출물·제안서 재활용 안 됨",
        "size": "1000인+",
        "source": "리서치 필요",
    },
    {
        "company": "서울대학교병원",
        "contact": "의료정보실",
        "email": "",
        "industry": "의료",
        "pain": "진료기록·연구논문 검색, 개인정보 규제",
        "size": "5000인+",
        "source": "리서치 필요",
    },
    {
        "company": "삼성서울병원",
        "contact": "정보전략팀",
        "email": "",
        "industry": "의료",
        "pain": "EMR 데이터 연동 검색 필요",
        "size": "3000인+",
        "source": "리서치 필요",
    },
    {
        "company": "현대자동차",
        "contact": "제조기술연구소",
        "email": "",
        "industry": "제조",
        "pain": "도면·기술문서·매뉴얼 방대, 검색 엔진 부재",
        "size": "10000인+",
        "source": "리서치 필요",
    },
    {
        "company": "한화에어로스페이스",
        "contact": "기술기획팀",
        "email": "",
        "industry": "제조/방산",
        "pain": "기술 문서 보안 + 검색, 온프레미스 필수",
        "size": "5000인+",
        "source": "리서치 필요",
    },
    {
        "company": "NH투자증권",
        "contact": "IT기획부",
        "email": "",
        "industry": "금융",
        "pain": "상품설명서·컴플라이언스 문서, 규제 감사",
        "size": "2000인+",
        "source": "리서치 필요",
    },
    {
        "company": "카카오뱅크",
        "contact": "Tech기획팀",
        "email": "",
        "industry": "핀테크",
        "pain": "내부 위키·기술문서 폭증, 검색 효율 저하",
        "size": "1000인+",
        "source": "리서치 필요",
    },
]

# ─── 이메일 템플릿 ───

SUBJECT = "[문서AI] {company}님, 내부 문서 검색에 하루 30분 쓰고 계신가요?"

BODY = """안녕하세요, {contact} 담당자님.

저는 문서AI(기업용 AI 문서검색 솔루션)의 이진이라고 합니다.

귀사처럼 {industry} 분야에서는 {pain} 문제로 
직원분들이 매일 30분 이상 문서 찾기에 소비하고 계실 거라 생각합니다.

저희 문서AI는 이런 문제를 해결합니다:

✅ 86,266건 문서를 0.8초 만에 검색
✅ 100% 온프레미스 — 데이터 외부 유출 Zero
✅ 구축 3일, 기존 NAS/SharePoint 그대로 연동
✅ 한글 + 영문 + 코드 완벽 지원

20인 기업 기준 연 2,400만원의 인건비 절감 효과가 있습니다.
도입 비용은 월 50만원부터라 ROI 4배 이상입니다.

👉 데모 영상: https://youtube.com/watch?v=umplsh52_Io
👉 상세 정보: (랜딩 페이지 URL)

샘플 문서 100건만 주시면 3일 안에 무료 PoC를 진행해드립니다.
{company}에 꼭 필요한 솔루션이라고 확신합니다.

가능하신 시간에 15분만 통화나 미팅 가능하실까요?

감사합니다.
이진 드림
misakini1000@gmail.com
"""

SHORT_BODY = """안녕하세요 {contact} 담당자님,

{company}의 {industry} 업무 특성상 {pain} 문제로
문서 검색에 많은 시간을 쓰고 계실 것 같아 연락드립니다.

문서AI는 86,266건 문서를 0.8초 만에 검색하는 온프레미스 AI 솔루션입니다.
구축 3일, 월 50만원부터. 20인 기업 기준 연 2,400만원 인건비 절감.

👉 데모: https://youtube.com/watch?v=umplsh52_Io

샘플 문서 100건 무료 PoC 가능합니다. 15분 통화 어떠실까요?

이진 / misakini1000@gmail.com
"""

def init_targets():
    if not TARGETS_FILE.exists():
        TARGETS_FILE.write_text(json.dumps(DEFAULT_TARGETS, ensure_ascii=False, indent=2))
        print(f"✅ 타겟 리스트 생성: {TARGETS_FILE}")
    else:
        print(f"📋 기존 타겟: {TARGETS_FILE}")

def show_targets():
    targets = json.loads(TARGETS_FILE.read_text())
    for i, t in enumerate(targets):
        sent = get_sent_status(t["company"])
        status = "✅ 발송됨" if sent else "⏳ 대기"
        email = t.get("email") or "(이메일 미확보)"
        print(f"{i+1:2d}. [{status}] {t['company']} | {t['industry']} | {email} | {t['pain'][:40]}...")

def get_sent_status(company):
    if not SENT_FILE.exists():
        return None
    sent = json.loads(SENT_FILE.read_text())
    return sent.get(company)

def mark_sent(company):
    sent = {}
    if SENT_FILE.exists():
        sent = json.loads(SENT_FILE.read_text())
    sent[company] = datetime.now().isoformat()
    SENT_FILE.write_text(json.dumps(sent, ensure_ascii=False, indent=2))

def preview_email(index):
    targets = json.loads(TARGETS_FILE.read_text())
    t = targets[index]
    print(f"\n{'='*60}")
    print(f"TO: {t.get('email') or '(이메일 주소 필요!)'}")
    print(f"SUBJECT: {SUBJECT.format(**t)}")
    print(f"{'='*60}")
    print(BODY.format(**t))
    print(f"{'='*60}")

def send_via_gmail(index):
    """Gmail Chrome 세션으로 이메일 작성"""
    targets = json.loads(TARGETS_FILE.read_text())
    t = targets[index]
    
    if not t.get("email"):
        print(f"❌ {t['company']}: 이메일 주소 없음. 먼저 리서치 필요.")
        return
    
    subject = SUBJECT.format(**t)
    body = BODY.format(**t)
    
    # URL encode for Gmail compose
    import urllib.parse
    mailto = f"https://mail.google.com/mail/?view=cm&fs=1&to={t['email']}&su={urllib.parse.quote(subject)}&body={urllib.parse.quote(body)}"
    
    # Open in Chrome
    script = f'tell application "Google Chrome" to tell window 1 to set URL of active tab to "{mailto}"'
    subprocess.run(["osascript", "-e", script], check=True)
    
    print(f"📧 Gmail 작성창 열림: {t['company']} → {t['email']}")
    print(f"   제목: {subject[:60]}...")
    print(f"   ⚠️ 전송 버튼은 직접 눌러야 함 (Gmail 보안)")

def research_email(index):
    """Crunchbase/웹 검색으로 이메일 찾기"""
    targets = json.loads(TARGETS_FILE.read_text())
    t = targets[index]
    print(f"🔍 {t['company']} 이메일 리서치 필요")
    print(f"   검색어: {t['company']} {t['contact']} 이메일")
    print(f"   또는: site:linkedin.com {t['company']} IT기획")
    # TODO: web_search 연동

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("사용법:")
        print("  python3 b2b_outreach.py init       # 타겟 리스트 생성")
        print("  python3 b2b_outreach.py list       # 타겟 목록 보기")
        print("  python3 b2b_outreach.py preview N  # N번 타겟 이메일 미리보기")
        print("  python3 b2b_outreach.py send N     # Gmail로 N번 타겟에 발송 (작성창 열림)")
        print("  python3 b2b_outreach.py research N # N번 타겟 이메일 리서치")
        sys.exit(0)
    
    cmd = sys.argv[1]
    
    if cmd == "init":
        init_targets()
    elif cmd == "list":
        show_targets()
    elif cmd == "preview":
        preview_email(int(sys.argv[2]) - 1)
    elif cmd == "send":
        send_via_gmail(int(sys.argv[2]) - 1)
    elif cmd == "research":
        research_email(int(sys.argv[2]) - 1)
    else:
        print(f"알 수 없는 명령: {cmd}")
