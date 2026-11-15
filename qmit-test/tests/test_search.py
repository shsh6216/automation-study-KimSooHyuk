import pytest
import os
import re
from dotenv import load_dotenv
from playwright.sync_api import Page, expect
from test_login import 로그인

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
QMIT_ID = os.getenv("QMIT_ID")
QMIT_PW = os.getenv("QMIT_PW")

# 필수 설정값 확인
if not BASE_URL:
    pytest.exit("BASE_URL이 없습니다.")

if not QMIT_ID:
    pytest.exit("QMIT_ID가 없습니다.")

if not QMIT_PW:
    pytest.exit("QMIT_PW가 없습니다.")


def test_제목_검색(page:Page):
    로그인(page, QMIT_ID, QMIT_PW)

    page.get_by_role("button", name="프로젝트 찾기").click()
    page.get_by_placeholder("제목을 입력해주세요.").fill("쇼핑몰")
    page.get_by_placeholder("제목을 입력해주세요.").press("Enter")

    # 2026-11-22 기준, 쇼핑몰 검색 기록 7개
    expect(page.get_by_text("쇼핑몰")).to_have_count(7)

def test_검색_결과_없음(page:Page):
    로그인(page, QMIT_ID, QMIT_PW)

    page.get_by_role("button", name="프로젝트 찾기").click()
    page.get_by_placeholder("제목을 입력해주세요.").fill("리드워크")
    page.get_by_placeholder("제목을 입력해주세요.").press("Enter")
    
    검색_결과_없음_안내_문구 = "찾으시는 프로젝트의 검색어가 맞는지 다시 한번 확인해주세요."
    expect(page.get_by_text("찾으시는 프로젝트의 검색어가 맞는지 다시 한번 확인해주세요.")).to_have_text(검색_결과_없음_안내_문구)

def test_진행_중만_보기(page:Page):
    로그인(page, QMIT_ID, QMIT_PW)
    
    page.get_by_role("button", name="프로젝트 찾기").click()
    스위치 = page.get_by_role("checkbox")  
    스위치.check()

    expect(스위치).to_be_checked()
    expect(page).to_have_url(re.compile(r"isActvProjYn=Y"))

    