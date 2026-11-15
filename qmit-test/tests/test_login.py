import pytest
import os
import re
from dotenv import load_dotenv
from playwright.sync_api import Page, expect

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

def 로그인(page:Page, QMIT_ID : str, QMIT_PW : str):
    page.goto(BASE_URL)
    page.get_by_role("button", name="로그인", exact=True).click()
    page.get_by_placeholder("이메일을 입력해주세요.").fill(QMIT_ID)
    page.get_by_placeholder("비밀번호를 입력해주세요.").fill(QMIT_PW)
    page.get_by_role("button", name="로그인 하기").click()
    
def test_로그인_성공(page:Page):
    로그인(page, QMIT_ID, QMIT_PW)
    
    expect(page.get_by_role("button", name="마이페이지")).to_be_visible()
    expect(page).to_have_url(f"{BASE_URL}/")

def test_틀린_비밀번호(page:Page):
    로그인(page, QMIT_ID, "Wrong1234!@#")

    틀린_비밀번호_오류_문구 = "입력하신 정보가 맞지 않습니다.다시 한번 확인해주세요."
    expect(page.get_by_text("입력하신 정보가 맞지 않습니다")).to_have_text(틀린_비밀번호_오류_문구)
    expect(page).to_have_url(f"{BASE_URL}/login")

def test_가입하지_않은_이메일(page:Page):
    로그인(page,"shsh6216@gmail.com", "Wrong1234!@#")

    가입하지_않은_이메일_오류_문구 = "입력하신 정보가 맞지 않습니다.다시 한번 확인해주세요."
    expect(page.get_by_text("입력하신 정보가 맞지 않습니다.")).to_have_text(가입하지_않은_이메일_오류_문구)

def test_이메일_형식_오류(page:Page):
    로그인(page, "WrongID1234", "Wrong1234!@#")

    이메일_형식_오류_문구 = "이메일이 올바르지 않습니다. 다시 한번 확인해주세요."
    expect(page.get_by_text("이메일이 올바르지 않습니다.")).to_have_text(이메일_형식_오류_문구)

def test_로그인_버튼_활성화(page:Page):
    page.goto(BASE_URL)
    page.get_by_role("button", name="로그인", exact=True).click()
    expect(page.get_by_role("button", name="로그인 하기")).to_be_disabled()

    page.get_by_placeholder("이메일을 입력해주세요.").fill(QMIT_ID)
    expect(page.get_by_role("button", name="로그인 하기")).to_be_disabled()

    page.get_by_placeholder("비밀번호를 입력해주세요.").fill(QMIT_PW)
    expect(page.get_by_role("button", name="로그인 하기")).to_be_enabled()
        

def test_로그아웃(page:Page):
    로그인(page, QMIT_ID, QMIT_PW)
    page.get_by_role("button", name="마이페이지").click()
    page.get_by_role("button", name="로그아웃").click()
    expect(page.get_by_role("button", name="로그인"))
    