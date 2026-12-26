from playwright.sync_api import Page, expect


def test_frames(page: Page):
    page.goto("https://ui.vision/demo/webtest/frames/")


    frames = page.frames
    print("No of frames: ", len(frames))

    frame1 = page.frame(url="https://ui.vision/demo/webtest/frames/frame_1")
    frame1.locator("input[name='mytext1']").fill("Welcome to Frame 1")

    frame2 = page.frame(url="https://ui.vision/demo/webtest/frames/frame_2")
    frame2.locator("input[name='mytext2']").fill("Welcome to Frame 2")

    frame3 = page.frame(url="https://ui.vision/demo/webtest/frames/frame_3")
    frame3.locator("input[name='mytext3']").fill("Welcome to Frame 3")
    child_frames = frame3.child_frames
    print("No of child frames: ", len(child_frames))
    inner_frame = child_frames[0]
    inner_frame.get_by_label("I am a human").check()

    frame4 = page.frame(url="https://ui.vision/demo/webtest/frames/frame_4")
    frame4.locator("input[name='mytext4']").fill("Welcome to Frame 4")

    frame5 = page.frame(url="https://ui.vision/demo/webtest/frames/frame_5")
    frame5.locator("input[name='mytext5']").fill("Welcome to Frame 5")
    frame5.locator("a[href='https://a9t9.com']").click()
    # img[alt='Ui.Vision by a9t9 software - Image-Driven Automation']
    logo = frame5.get_by_alt_text("Ui.Vision by a9t9 software - Image-Driven Automation")
    expect(logo).to_be_visible()

    page.wait_for_timeout(5000)

