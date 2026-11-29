import pytest
import os
from dotenv import load_dotenv
from playwright.sync_api import Page, expect
import time
import re

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
QMIT_ID = os.getenv("QMIT_ID")
QMIT_PW = os.getenv("QMIT_PW")



def 로그인(page:Page, QMIT_ID : str, QMIT_PW : str):
    page.goto(BASE_URL)
    page.get_by_role("button", name="로그인", exact=True).click()
    page.get_by_placeholder("이메일을 입력해주세요.").fill(QMIT_ID)
    page.get_by_placeholder("비밀번호를 입력해주세요.").fill(QMIT_PW)
    page.get_by_role("button", name="로그인 하기").click()

def 등록방식(page:Page):
    page.get_by_role("button", name="프로젝트 등록", exact=True).click()
    page.get_by_test_id("project-registration-type-quote-request-btn").click()
    
    # 다음
    expect(page.get_by_role("button", name="다음", exact=True)).to_be_enabled()
    page.get_by_role("button", name="다음", exact=True).click()

def 기본정보(page:Page, 프로젝트명):
    # 프로젝트 명
    page.get_by_test_id("project-name-input").get_by_role("textbox").fill(프로젝트명)

    # 검증 서비스
    page.get_by_test_id("job-div-cd-chips").get_by_role("button", name="기능 테스트", exact=True).click()
    
    # 검증 대상
    page.get_by_test_id("task-div-cd-chips").get_by_role("button", name="#WEB", exact=True).click()
    page.get_by_test_id("task-div-cd-chips").get_by_role("button", name="#AI", exact=True).click()
    
    # 활용 Tool
    page.get_by_test_id("open-util-modal").click()
    jira = page.get_by_text("Jira", exact=True)
    jira.scroll_into_view_if_needed()
    jira.click()
    expect(page.get_by_role("button", name="완료")).to_be_enabled()
   
    # 완료
    page.get_by_role("button", name="완료").click()
    
    # 다음
    expect(page.get_by_role("button", name="다음", exact=True)).to_be_enabled()
    page.get_by_role("button", name="다음", exact=True).click()

def 근무정보(page:Page):
    # 희망 근무일
    근무일_연도 = page.get_by_test_id("start-day-picker").get_by_test_id("year-input").get_by_role("textbox")
    근무일_연도.fill("2027"); page.keyboard.press("Tab")
    
    근무일_월 = page.get_by_test_id("start-day-picker").get_by_test_id("month-input").get_by_role("textbox")
    근무일_월.fill("12"); page.keyboard.press("Tab")

    근무일_일 = page.get_by_test_id("start-day-picker").get_by_test_id("day-input").get_by_role("textbox")
    근무일_일.fill("30"); page.keyboard.press("Tab")
    
    # 모집 마감일
    마감일_연도 = page.get_by_test_id("rcrt-end-day-picker").get_by_test_id("year-input").get_by_role("textbox")
    마감일_연도.fill("2027"); page.keyboard.press("Tab")

    마감일_월 = page.get_by_test_id("rcrt-end-day-picker").get_by_test_id("month-input").get_by_role("textbox")
    마감일_월.fill("1"); page.keyboard.press("Tab")
    
    마감일_일 = page.get_by_test_id("rcrt-end-day-picker").get_by_test_id("day-input").get_by_role("textbox")
    마감일_일.fill("1"); page.keyboard.press("Tab")
    
    # 예상 기간
    기간 = page.get_by_test_id("pird-div-cd-select")
    기간.get_by_role("combobox").click()
    page.get_by_role("option", name="주", exact=True).click()
    예상기간 = page.get_by_test_id("pird-value-input").get_by_role("textbox")
    예상기간.fill("2"); page.keyboard.press("Tab")
   
    # 근무방식
    page.get_by_test_id("work-div-cd-radio").get_by_text("비상주", exact=True).click()

    # 근무시간
    출근시간_시간 = page.get_by_test_id("work-start-time-picker").get_by_test_id("hour-input").get_by_role("textbox")
    출근시간_시간.fill("10"); page.keyboard.press("Tab")
    출근시간_분 = page.get_by_test_id("work-start-time-picker").get_by_test_id("minute-input").get_by_role("textbox")
    출근시간_분.fill("0"); page.keyboard.press("Tab")

    퇴근시간_시간 = page.get_by_test_id("work-end-time-picker").get_by_test_id("hour-input").get_by_role("textbox")
    퇴근시간_시간.fill("7"); page.keyboard.press("Tab")
    퇴근시간_분 = page.get_by_test_id("work-end-time-picker").get_by_test_id("minute-input").get_by_role("textbox")
    퇴근시간_분.fill("0"); page.keyboard.press("Tab")

    # 다음
    expect(page.get_by_role("button", name="다음", exact=True)).to_be_enabled()
    page.get_by_role("button", name="다음", exact=True).click()

def 기능_테스트_정보(page:Page):
    # 프로젝트 설명 및 주요담당 업무
    page.get_by_test_id("project-description-input").get_by_role("textbox").fill("테스트 1")

    # 업무범위
    page.get_by_test_id("project-task-range-input").get_by_role("textbox").fill("테스트 2")
    
    # 기타 전달사항 및 우대사항
    page.get_by_test_id("project-etc-info-input").get_by_role("textbox").fill("테스트 3")

    # 파일 자료
    첨부_파일 = r"C:\Users\K\Desktop\첨부 파일.png"
    page.get_by_test_id("project-files-input").set_input_files(첨부_파일)
    expect(page.get_by_test_id("attached-file")).to_have_text("첨부 파일.png")

    # 첨부 파일 삭제
    page.get_by_test_id("attached-file").locator("svg.cursor-pointer").click()

    # 다음
    expect(page.get_by_role("button", name="다음", exact=True)).to_be_enabled()
    page.get_by_role("button", name="다음", exact=True).click()

def 엔지니어_정보(page:Page):
    page.get_by_text("필요한 인원만 알고 있어요", exact=True).click()
    page.get_by_test_id("engineer.junior.count.input").locator(".v-field__append-inner").click()

    page.get_by_text("PC 장비를 지원합니다.", exact=True).click()

    # 다음
    expect(page.get_by_role("button", name="다음", exact=True)).to_be_enabled()
    page.get_by_role("button", name="다음", exact=True).click()

def 담당자_정보(page:Page):
    # 담당자 이름
    담당자_이름 = page.get_by_test_id("manager-name-input").get_by_role("textbox")
    담당자_이름.clear()
    담당자_이름.fill("김수혁")
    expect(담당자_이름).to_have_value("김수혁")

    # 담당자 휴대폰 번호
    담당자_휴대폰_번호 = page.get_by_test_id("manager-phone-input").get_by_role("textbox")
    담당자_휴대폰_번호.clear()
    담당자_휴대폰_번호.fill("01062162936")
    expect(담당자_휴대폰_번호).to_have_value("010-6216-2936")

    # 담당자 이메일
    담당자_이메일 = page.get_by_test_id("manager-email-input").get_by_role("textbox")
    담당자_이메일.clear()
    담당자_이메일.fill("shsh6216@naver.com")
    expect(담당자_이메일).to_have_value("shsh6216@naver.com")

    # 다음
    expect(page.get_by_role("button", name="다음", exact=True)).to_be_enabled()
    page.get_by_role("button", name="다음", exact=True).click()

def 회사_정보(page:Page):
    page.get_by_test_id("company-biz-reg-no-input").click()

    # 사업자 진위여부 확인
    # 회사명
    page.get_by_test_id("biz-verify-company-name").get_by_role("textbox").fill("테스트")
    
    # 사업자등록번호
    page.get_by_test_id("biz-verify-biz-no").get_by_role("textbox").fill("2026112900")
    
    # 대표자명
    page.get_by_test_id("biz-verify-ceo-name").get_by_role("textbox").fill("김수혁")
    
    # 설립입
    설립일_연도 = page.get_by_test_id("year-input").get_by_role("textbox")
    설립일_연도.fill("2026"); page.keyboard.press("Tab")

    설립일_월 = page.get_by_test_id("month-input").get_by_role("textbox")
    설립일_월.fill("1"); page.keyboard.press("Tab")

    설립일_일 = page.get_by_test_id("day-input").get_by_role("textbox")
    설립일_일.fill("1"); page.keyboard.press("Tab")

    # 사업자 확인
    expect(page.get_by_role("button", name="사업자 확인", exact=True)).to_be_enabled()
    page.get_by_role("button", name="사업자 확인", exact=True).click()

    # 회사 주소
    with page.expect_popup() as 팝업_정보:
        page.get_by_test_id("company-addr-input").click()
    검색 = 팝업_정보.value.frame_locator("iframe")
    검색.locator("#region_name").fill("가산디지털1로 1")
    검색.locator("#region_name").press("Enter")
    검색.locator(".link_post").first.click()
  
    page.get_by_test_id("company-addr-detail-input").get_by_role("textbox").fill("1004호")

    # 다음
    expect(page.get_by_role("button", name="다음", exact=True)).to_be_enabled()
    page.get_by_role("button", name="다음", exact=True).click()

def 약관동의(page:Page):
    생성하기 = page.get_by_test_id("submit-btn")
    expect(생성하기).to_be_disabled()
    page.get_by_test_id("service-terms-btn").click()
    expect(생성하기).to_be_disabled()
    page.get_by_test_id("privacy-terms-btn").click()
    expect(생성하기).to_be_enabled()
  
def test_프로젝트_등록(page:Page):
    프로젝트명 = "[자동화 교육] 등록 실습 " + time.strftime("%m%d-%H%M%S")
    로그인(page, QMIT_ID, QMIT_PW)
    등록방식(page)
    기본정보(page, 프로젝트명)
    근무정보(page)
    기능_테스트_정보(page)
    엔지니어_정보(page)
    담당자_정보(page)
    회사_정보(page)
    약관동의(page)
