from microbit import *

# micro:bit で、物が動いてから止まるまでの時間を測る
# 使い方: python.microbit.org に貼って micro:bit に書き込む
# micro:bit を測りたい物に固定して置き、物を動かすだけ。
# 止まって 0.5 秒たつと、かかった時間が LED に秒で流れる。
# パソコンにつないでいれば、ミリ秒単位の数字もシリアルに出力される。

THRESHOLD = 250   # これ以上変化したら「動いた」と判定
STOP_MS = 500     # 500ms 静かだったら「止まった」と判定
INTERVAL = 10     # 10msごとに測る

def moving():
    return abs(accelerometer.get_strength() - 1024) > THRESHOLD

while True:
    if moving():
        start = running_time()
        last_move = start
        while True:
            if moving():
                last_move = running_time()
            elif running_time() - last_move > STOP_MS:
                break
            sleep(INTERVAL)
        elapsed = last_move - start
        display.scroll("%.2fs" % (elapsed / 1000))
        print(elapsed)
    sleep(INTERVAL)
