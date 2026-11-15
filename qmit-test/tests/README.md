<<<<<<< HEAD
## 1. 실행환경 준비 방법
=======
## 첫번째 pytest -v 결과
test_login.py::test_로그인_성공[chromium] PASSED                                                                                                                                                                                             [ 11%]
test_login.py::test_틀린_비밀번호[chromium] PASSED                                                                                                                                                                                           [ 22%]
test_login.py::test_가입하지_않은_이메일[chromium] PASSED                                                                                                                                                                                    [ 33%]
test_login.py::test_이메일_형식_오류[chromium] PASSED                                                                                                                                                                                        [ 44%]
test_login.py::test_로그인_버튼_활성화[chromium] PASSED                                                                                                                                                                                      [ 55%]
test_login.py::test_로그아웃[chromium] PASSED                                                                                                                                                                                                [ 66%]
test_search.py::test_제목_검색[chromium] PASSED                                                                                                                                                                                              [ 77%]
test_search.py::test_검색_결과_없음[chromium] PASSED                                                                                                                                                                                         [ 88%]
test_search.py::test_진행_중만_보기[chromium] PASSED                                                                                                                                                                                         [100%]

=============================================================================================================== 9 passed in 17.83s ================================================================================================================

## 두번째 pytest -v 결과
test_login.py::test_로그인_성공[chromium] PASSED                                                                                                                                                                                             [ 11%]
test_login.py::test_틀린_비밀번호[chromium] PASSED                                                                                                                                                                                           [ 22%]
test_login.py::test_가입하지_않은_이메일[chromium] PASSED                                                                                                                                                                                    [ 33%]
test_login.py::test_이메일_형식_오류[chromium] PASSED                                                                                                                                                                                        [ 44%]
test_login.py::test_로그인_버튼_활성화[chromium] PASSED                                                                                                                                                                                      [ 55%]
test_login.py::test_로그아웃[chromium] PASSED                                                                                                                                                                                                [ 66%]
test_search.py::test_제목_검색[chromium] PASSED                                                                                                                                                                                              [ 77%]
test_search.py::test_검색_결과_없음[chromium] PASSED                                                                                                                                                                                         [ 88%]
test_search.py::test_진행_중만_보기[chromium] PASSED                                                                                                                                                                                         [100%]

=============================================================================================================== 9 passed in 17.95s ================================================================================================================

## assert page.url
10회 반복 수행하여도 pass되어 실패 확인이 불가하였습니다.

def test_로그인_성공(page:Page):
    로그인(page, QMIT_ID, QMIT_PW)
    
    expect(page.get_by_role("button", name="마이페이지")).to_be_visible()
    assert page.url == f"{BASE_URL}/"
>>>>>>> 581fe8f (4주차 액션과검증)
