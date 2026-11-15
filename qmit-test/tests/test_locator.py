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

# 카드 개수
def qmit_total_cards(page, last_page):
    page.get_by_role("button", name="1", exact=True).click()
    total_cards = 0
    
    for i in range(1, last_page + 1):
        cards = page.get_by_test_id("project-list-item").count()
        total_cards += cards
        
        if i < last_page:
            page.locator(".svg-inline--fa.fa-chevron-right").last.click()
            page.wait_for_timeout(500)
            
    return total_cards

# 선정 진행 중인 카드 개수     
def qmit_progress_cards(page, last_page):
    page.get_by_role("button", name="1", exact=True).click()
    total_progress_cards = 0
 
    for i in range(1, last_page + 1):
        progress_cards = page.get_by_test_id("project-list-item").filter(has_text="선정 진행 중").count()
        total_progress_cards += progress_cards
     
        if i < last_page:
            page.locator(".svg-inline--fa.fa-chevron-right").last.click()
            page.wait_for_timeout(500)

    return total_progress_cards

# 비상주와 구분한 상주 필터
def qmit_filter(page):
    page.get_by_test_id("btn").filter(has_text=re.compile(r"^상주$")).nth(0).click()
    total_filter_cards = 0

    last_page = int(page.locator(".last-button.paginate-buttons").inner_text())
    
    for i in range(1, last_page + 1):
        filter_cards = page.get_by_test_id("project-list-item")

        for k in range(filter_cards.count()):
            region = filter_cards.nth(k).locator(".text-sm.text-text-1")
            expect(region.first).to_be_visible()
    
        if i < last_page:
            page.locator(".svg-inline--fa.fa-chevron-right").last.click()
            page.wait_for_timeout(500)
                

def test_qmit(page:Page):
    page.goto(BASE_URL)
    expect(page.get_by_text("로그인")).to_be_visible()
    
    # data-cy 확인
    print(page.get_by_test_id("login-btn").count())

    # 프로젝트 찾기 진입
    page.locator("#top_menu_project_search").click()
    expect(page.get_by_test_id("project-list-item").first).to_be_visible()

    # 마지막 페이지 확인
    last_page = int(page.locator(".last-button.paginate-buttons").inner_text())

    total_cards= qmit_total_cards(page, last_page)
    total_progress_cards = qmit_progress_cards(page, last_page)
    
    print("카드 개수 :",total_cards, "개")
    print("선정 진행 중인 카드 개수 :",total_progress_cards, "개")

    qmit_filter(page)

    # 세 번째 카드 제목 추출
    # 제목에 data-cy, id가 없어서 class로 추출하였음
    card3 = page.get_by_test_id("project-list-item").nth(2)
    title = card3.locator(".mt-4.text-xl.font-medium.font-semibold.text-text-0.line-clamp-2.text-ellipsis.break-all").inner_text()
    print("세 번째 카드 제목 :", title)
