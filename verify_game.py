from playwright.sync_api import sync_playwright
import time

URL = "file:///home/rollingtherock/dev/gunwire/index.html"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1000, "height": 620})
    page.goto(URL)
    page.wait_for_timeout(600)

    # 1. 标题界面
    page.screenshot(path="shot1_title.png")
    scene = page.evaluate("scene")
    print("title scene:", scene)
    assert scene == "title"

    # 2. 进入 VS AI
    page.keyboard.press("1")
    page.wait_for_timeout(700)
    scene = page.evaluate("scene")
    print("after press 1:", scene)
    assert scene == "playing"

    # 3. 玩家开火几次，验证后坐力与曳光
    for _ in range(3):
        page.keyboard.press("Space")
        page.wait_for_timeout(260)
    page.screenshot(path="shot2_playing.png")
    moving = page.evaluate("Math.hypot(blue.vx, blue.vy) > 50")
    nbullets = page.evaluate("bullets.length")
    print("blue moving after recoil:", moving, "| bullets in flight:", nbullets)

    # 4. 等 AI 开火（红枪应自动射击）
    page.wait_for_timeout(2500)
    ai_fired = page.evaluate("red.cooldown > 0 || bullets.length > 0 || Math.hypot(red.vx, red.vy) > 30")
    print("AI active (fired/moving):", ai_fired)
    page.screenshot(path="shot3_ai.png")

    # 5. 强制命中红枪，验证碎裂与结算
    page.evaluate("bullets.push(new Bullet(red.x, red.y, 0, blue.palette['#']))")
    page.wait_for_timeout(400)
    scene = page.evaluate("scene")
    alive = page.evaluate("red.alive")
    nfrag = page.evaluate("fragments.length")
    print("after hit: scene =", scene, "| red.alive =", alive, "| fragments =", nfrag)
    assert scene == "over" and alive == False and nfrag > 0
    page.screenshot(path="shot4_explosion.png")

    # 6. R 重开
    page.keyboard.press("r")
    page.wait_for_timeout(300)
    scene = page.evaluate("scene")
    print("after R:", scene)
    assert scene == "playing"

    browser.close()
    print("ALL CHECKS PASSED")
