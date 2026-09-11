def solution(rank, attendance):
    sorted_rank=[]
    for index, rank_attend in enumerate(zip(rank, attendance)):
        if rank_attend[1] == True:
            sorted_rank.append((rank_attend[0], index))
    sorted_rank=sorted(sorted_rank, reverse=False)

    return 10000*sorted_rank[0][1]+100*sorted_rank[1][1]+sorted_rank[2][1]