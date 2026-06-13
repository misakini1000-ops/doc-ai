#!/bin/bash
# 문서AI 데모 — 자동 재생 스크립트
# 5개 검색어를 순차 실행하면서 터미널 데모를 보여줌

DOC_AI="/Users/leejin/SHARED_WORKSPACE/projects/doc-ai/doc_ai_demo.py"
PYTHON="/Users/leejin/.venv-video/bin/python3"

# 컬러
GREEN='\033[0;32m'
CYAN='\033[0;36m'
YELLOW='\033[1;33m'
NC='\033[0m'

clear
echo ""
echo ""
echo -e "${CYAN}╔══════════════════════════════════════════════════════╗${NC}"
echo -e "${CYAN}║                                                      ║${NC}"
echo -e "${CYAN}║        📄 문서AI — 기업 내부 문서 검색 솔루션        ║${NC}"
echo -e "${CYAN}║        86,266개 문서를 1초 안에 검색                    ║${NC}"
echo -e "${CYAN}║                                                      ║${NC}"
echo -e "${CYAN}╚══════════════════════════════════════════════════════╝${NC}"
echo ""
echo -e "${GREEN}  데모 시작...${NC}"
sleep 3
clear

# 검색 1: 한국어 비즈니스
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${YELLOW}  검색 1: AI 자동화 비즈니스${NC}"
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""
echo -e "  ${GREEN}$ ${NC}doc_ai_search.py \"AI 자동화 비즈니스\""
echo ""
sleep 1
$PYTHON "$DOC_AI" "AI 자동화 비즈니스"
sleep 4
clear

# 검색 2: 기술 문서
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${YELLOW}  검색 2: LLM 파인튜닝 방법${NC}"
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""
echo -e "  ${GREEN}$ ${NC}doc_ai_search.py \"LLM 파인튜닝 방법\""
echo ""
sleep 1
$PYTHON "$DOC_AI" "LLM 파인튜닝 방법"
sleep 4
clear

# 검색 3: 한영 혼합
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${YELLOW}  검색 3: Python 데이터 분석 자동화${NC}"
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""
echo -e "  ${GREEN}$ ${NC}doc_ai_search.py \"Python 데이터 분석 자동화\""
echo ""
sleep 1
$PYTHON "$DOC_AI" "Python 데이터 분석 자동화"
sleep 4
clear

# 검색 4: 영문 검색
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${YELLOW}  검색 4: enterprise document AI search solution${NC}"
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""
echo -e "  ${GREEN}$ ${NC}doc_ai_search.py \"enterprise document AI search\""
echo ""
sleep 1
$PYTHON "$DOC_AI" "enterprise document AI search"
sleep 4
clear

# 검색 5: 실용 예시
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${YELLOW}  검색 5: Git 커밋 메시지 컨벤션${NC}"
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""
echo -e "  ${GREEN}$ ${NC}doc_ai_search.py \"Git 커밋 메시지 컨벤션\""
echo ""
sleep 1
$PYTHON "$DOC_AI" "Git 커밋 메시지 컨벤션"
sleep 4
clear

# 마무리
echo ""
echo ""
echo -e "${CYAN}╔══════════════════════════════════════════════════════╗${NC}"
echo -e "${CYAN}║                                                      ║${NC}"
echo -e "${CYAN}║   📄 문서AI — 지식 검색의 새로운 기준                  ║${NC}"
echo -e "${CYAN}║                                                      ║${NC}"
echo -e "${CYAN}║   ✓ 86,266문서 · 0.8초 검색                            ║${NC}"
echo -e "${CYAN}║   ✓ 한글+영문+코드 완벽 지원                            ║${NC}"
echo -e "${CYAN}║   ✓ 온프레미스 · 보안 이슈 없음                         ║${NC}"
echo -e "${CYAN}║                                                      ║${NC}"
echo -e "${CYAN}║   🔗 문의: misakini1000@gmail.com                     ║${NC}"
echo -e "${CYAN}║                                                      ║${NC}"
echo -e "${CYAN}╚══════════════════════════════════════════════════════╝${NC}"
echo ""
sleep 5
