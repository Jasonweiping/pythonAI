def tracking_report(history, n=None, position="first", show_details=False):
    if not history:
        print("history is empty")
        return
    if position not in ("first", "last", "all"):
        print("Invalid position")
        return
    if position == "all":
        selected = history
        label = "全部"
    else:
        if n == None or n <= 0:
            print("Invalid number")
            return
        elif n > len(history):
            print("number超出", n - len(history))
            return
        elif position == "first":
            selected = history[:n]
            label = "前"
        elif position == "last":
            selected = history[-n:]
            label = "后"
        else:
            print("Invalid position")
            return

    suc = 0
    fail = 0
    suc_ave = []
    for i in selected:
        if i is not None:
            suc += 1
            suc_ave.append(i)
        else:
            fail += 1
    if suc_ave:
        print("平均", label ,len(selected) ," 轮的数据为", sum(suc_ave) / len(suc_ave))
    else:
        print(label,len(selected) ," 轮没有成功记录，无法计算平均步数。")
    print("成功了",suc,"次")
    print("失败了",fail,"次")
    suc_rate = suc / len(selected) * 100
    print("成功率:", suc_rate)
    if show_details:
        print(label, len(selected), "轮的数据:", selected)