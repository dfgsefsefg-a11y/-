def calc_tLi(DeltaV, I0, Iss, R0, Rss):
    """
    计算锂离子迁移数 tLi+
    参数：
        DeltaV : 极化电压 (V)
        I0     : 初始电流 (A)
        Iss    : 稳态电流 (A)
        R0     : 初始阻抗 (Ω)
        Rss    : 稳态阻抗 (Ω)
    返回：
        tLi+ : 锂离子迁移数
    """
    numerator = Iss * (DeltaV - I0 * R0)
    denominator = I0 * (DeltaV - Iss * Rss)
    tLi = numerator / denominator
    return tLi

# 示例：代入你给的数值
DeltaV = 0.01       # V
I0 = -0.00002984      # A
Iss =  -0.00000954  # A
R0 = 353.15        # ohm
Rss = 365.3       # ohm

tLi = calc_tLi(DeltaV, I0, Iss, R0, Rss)
print("tLi+ =", round(tLi, 3))