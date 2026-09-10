def solution(n):
    answer = [[0]*n for _ in range(n)]
    num=1
    top=0
    rig=n-1
    lef=0
    bot=n-1
    while top <= bot and lef <= rig:
        # top - lef > rig
        for col in range(lef, rig+1):
            answer[top][col] = num
            num+=1
        top+=1
        # rig - top > bot
        for row in range(top, bot+1):
            answer[row][rig] = num
            num+=1
        rig-=1
        # bot - rig > lef
        if top <= bot:
            for col in range(rig, lef-1, -1):
                answer[bot][col] = num
                num+=1
            bot-=1
        # lef - bot > top
        if lef <= rig:
            for row in range(bot, top-1, -1):
                answer[row][lef] = num
                num+=1
            lef+=1
    return answer