# # -*- coding: utf-8 -*-
# """
# Created on Mon Jun 26 21:53:19 2023
#
# @author: LB
# """
#
# ###  完整Demo
# from scipy.io import loadmat
# from nilearn import plotting
# # import scipy.io as scio
# import pylab as pl
# import numpy as np
#
# ERP_channel=loadmat('E:\erp_刘栋梁\data\90201\out\提插结果\ERP_channel.mat')
# erp = ERP_channel['ERP_channel']
# ch_names = ['Fp1','Fpz','Fp2','AF7','AF3','AF4','AF8','F7','F5','F3','F1','Fz','F2','F4','F6','F8','FT7','FC5','FC3','FC1','FCz','FC2','FC4','FC6','FT8','T7','C5','C3','C1','Cz','C2','C4','C6','T8','TP7','CP5','CP3','CP1','CPz','CP2','CP4','CP6','TP8','P7','P5','P3','P1','Pz','P2','P4','P6','P8','PO7','PO3','POz','PO4','PO8','O1','Oz','O2']
#
# # import numpy as np
#   # 网络节点强度（n*1）
#   # 可以根据节点的值控制节点的大小
#
# # -*- coding: utf-8 -*-
# """
# Created on Mon Jun 26 21:53:19 2023
#
# @author: LB
# """
#
# from nilearn import plotting
# # import scipy.io as scio
# import pylab as pl
# import numpy as np
#
# import scipy.stats as stats
# def func(erp,threshold):
#     N = 60  # 节点数量
#     # 初始化邻接矩阵
#     adj_matrix = np.zeros((N, N))
#     # 计算相关性并填充邻接矩阵
#     for i in range(N):
#         for j in range(N):
#             if i != j:
#                 corr, _ = stats.pearsonr(erp[i], erp[j])
#                 adj_matrix[i, j] = corr
#     # 阈值化（例如，保留相关性大于0.5的连接）
#     adj_matrix[adj_matrix < threshold] = 0
#     return adj_matrix
#
#
# def node_plot(data_mat):
#     data_position = [[-21.2, 66.9, 12.1],
#                      [1.4, 65.1, 11.3],
#                      [24.3, 66, 12.5],
#                      [-41.7, 52.8, 11.3],
#                      [-32.7, 48.4, 32.8],
#                      [35.1, 50.1, 31.1],
#                      [43.9, 52.7, 9.3],
#                      [-52.1, 28.6, 3.8],
#                      [-51.4, 26.7, 24.7],
#                      [-39.7, 25.3, 44.7],
#                      [-22.1, 26.8, 54.9],
#                      [0, 26.8, 60.6],
#                      [23.6, 28.2, 55.6],
#                      [41.9, 27.5, 43.9],
#                      [52.9, 28.7, 25.2],
#                      [53.2, 28.4, 3.1],
#                      [-59.2, 3.4, -2.1],
#                      [-59.1, 3, 26.1],
#                      [-45.5, 2.4, 51.3],
#                      [-24.7, 0.3, 66.4],
#                      [1, 1, 72.8],
#                      [26.1, 3.2, 66],
#                      [47.5, 4.6, 49.7],
#                      [60.5, 4.9, 25.5],
#                      [60.2, 4.7, -2.8],
#                      [-65.8, -17.8, -2.9],
#                      [-63.6, -18.9, 25.8],
#                      [-49.1, -20.7, 53.2],
#                      [-25.1, -22.5, 70.1],
#                      [0.8, -21.9, 77.4],
#                      [26.7, -20.9, 69.5],
#                      [50.3, -18.8, 53],
#                      [65.2, -18, 26.4],
#                      [67.4, -18.5, -3.4],
#                      [-63.6, -44.7, -4],
#                      [-61.8, -46.2, 22.5], [-46.9, -47.7, 49.7], [
#                          -24, -49.1, 66.1], [0.7, -47.9, 72.6], [
#                          25.8, -47.1, 66], [49.5, -45.5, 50.7], [
#                          62.9, -44.6, 24.4], [64.6, -45.4, -3.7], [
#                          -55.9, -64.8, 0], [-52.7, -67.1, 19.9], [
#                          -41.4, -67.8, 42.4], [-21.6, -71.3, 52.6], [
#                          0.7, -69.3, 56.9], [24.4, -69.9, 53.5], [
#                          44.2, -65.8, 42.7], [54.4, -65.3, 20.2], [
#                          56.4, -64.4, 0.1], [-44, -81.7, 1.6], [
#                          -33.3, -84.3, 26.5], [0, -87.9, 33.5], [
#                          35.2, -82.6, 26.1], [43.3, -82, 0.7], [
#                          -25.8, -93.3, 7.7], [0.3, -97.1, 8.7], [25, -95.2, 6.2]]
#     strength=[ 1 ]*len(data_position)  # 网络节点强度（n*1）
#     strength_list = [i for i in strength]  # 可以根据节点的值控制节点的大小
#     node_color_list = ['#D2CCC5']*len(data_position)
#     figure1 = pl.figure(figsize=(12, 6))
#     plotting.plot_connectome(data_mat,
#                              data_position,
#                              node_color_list,
#                              colorbar=True,
#                              edge_cmap='rainbow',  # 用来显示边的强度
#                              edge_threshold=0.0,
#                              node_size=strength_list,
#                              # edge_vmin=2,
#                              # edge_vmax=3,
#                              alpha=0.7,
#                              figure=figure1
#                              )
#     # pl.savefig('.\\test.png', dpi=600)  # 输出文件的地址
#     plotting.show()
#
# erp1=erp[:,1000:1300]
# erp2=erp[:,2300:2600]
# erp3=erp[:,3000:3300]
# erp4=erp[:,3400:3700]
# erp5=erp[:,4000:4300]
# erp6=erp[:,4700:5000]
#
# a=abs(erp5)
#
# threshold=0.91
# func_matrix=func(erp1,threshold)
# node_plot((func_matrix))
#
# pass

# -*- coding: utf-8 -*-
"""
Created on Mon Jun 26 21:53:19 2023
@author: LB
"""
from scipy.io import loadmat
from nilearn import plotting
import pylab as pl
import numpy as np
import scipy.stats as stats

# ---------------------- 1. 加载数据 ----------------------
ERP_channel = loadmat(r'E:\erp_刘栋梁\data\90201\out\提插结果\ERP_channel.mat')  # 加r避免转义
erp = ERP_channel['ERP_channel']
ch_names = ['Fp1', 'Fpz', 'Fp2', 'AF7', 'AF3', 'AF4', 'AF8', 'F7', 'F5', 'F3', 'F1', 'Fz', 'F2', 'F4', 'F6', 'F8',
            'FT7', 'FC5', 'FC3', 'FC1', 'FCz', 'FC2', 'FC4', 'FC6', 'FT8', 'T7', 'C5', 'C3', 'C1', 'Cz', 'C2', 'C4',
            'C6', 'T8', 'TP7', 'CP5', 'CP3', 'CP1', 'CPz', 'CP2', 'CP4', 'CP6', 'TP8', 'P7', 'P5', 'P3', 'P1', 'Pz',
            'P2', 'P4', 'P6', 'P8', 'PO7', 'PO3', 'POz', 'PO4', 'PO8', 'O1', 'Oz', 'O2']


# ---------------------- 2. 计算加权邻接矩阵（含相关性） ----------------------
def func(erp, threshold):
    N = len(erp)  # 自动匹配节点数量
    adj_matrix = np.zeros((N, N))
    # 计算皮尔逊相关系数（填充邻接矩阵）
    for i in range(N):
        for j in range(N):
            if i != j:
                corr, _ = stats.pearsonr(erp[i], erp[j])
                adj_matrix[i, j] = corr
    # 阈值化：保留大于threshold的连接（绝对值）
    adj_matrix[np.abs(adj_matrix) < threshold] = 0
    return adj_matrix


# ---------------------- 3. 筛选非全0节点（核心：过滤无连接的节点） ----------------------
def filter_zero_nodes(adj_matrix):
    """
    筛选出邻接矩阵中「非全0行」的节点索引，并返回过滤后的邻接矩阵
    :param adj_matrix: 原始邻接矩阵 (N,N)
    :return: 过滤后的邻接矩阵 (M,M)、非全0节点的索引列表 (M,)
    """
    # 找出非全0行的节点索引（行求和>0 → 有连接的节点）
    non_zero_indices = np.where(np.sum(np.abs(adj_matrix), axis=1) > 0)[0]
    # 过滤邻接矩阵：只保留非全0行和列（保证矩阵对称）
    filtered_adj = adj_matrix[non_zero_indices][:, non_zero_indices]
    return filtered_adj, non_zero_indices


# ---------------------- 4. 计算节点连接度（强度）并映射为节点大小 ----------------------
def get_node_size(adj_matrix, min_size=50, max_size=500):
    """计算每个节点的连接强度，映射为节点大小"""
    # 计算节点强度：每个节点所有边的权重绝对值之和
    node_strength = np.sum(np.abs(adj_matrix), axis=1)

    # 归一化到 [0,1] 范围
    if np.max(node_strength) > np.min(node_strength):
        node_strength_norm = (node_strength - np.min(node_strength)) / (np.max(node_strength) - np.min(node_strength))
    else:
        node_strength_norm = np.ones_like(node_strength)

    # 映射到 [min_size, max_size]
    node_size = min_size + (max_size - min_size) * node_strength_norm
    return node_size.tolist()

from matplotlib.colors import LinearSegmentedColormap
def create_blue_white_orange_cmap():
    """
    创建自定义的蓝-白-橙颜色映射：
    - 负值（-1）：深蓝色
    - 零值（0）：白色
    - 正值（1）：橙色（可根据需求调整色号）
    """
    # 定义颜色节点（十六进制或RGB，按[值, 颜色]的顺序，值范围0~1）
    # 对应数值：-1 → 0（cmap的0位置），0 → 0.5（cmap的中间位置），1 → 1（cmap的1位置）
    colors = [
        (0.0, '#428BDF'),  # 深蓝色（对应-1）
        (0.5, '#ffffff'),  # 白色（对应0）
        (1.0, '#F49600')   # 橙色（对应1，与你原代码中的颜色呼应）
        # 若想要更亮的橙色，可改为#FF7F0E（matplotlib默认橙色）
    ]
    # 创建线性分段色阶
    cmap = LinearSegmentedColormap.from_list('blue_white_orange', colors, N=256)
    return cmap

# 初始化自定义色阶
bwo_cmap = create_blue_white_orange_cmap()
# ---------------------- 5. 绘制连接图（过滤全0节点） ----------------------
def node_plot(data_mat):
    # 原始节点MNI坐标（60个）
    data_position = [
        [-21.2, 66.9, 12.1], [1.4, 65.1, 11.3], [24.3, 66, 12.5],
        [-41.7, 52.8, 11.3], [-32.7, 48.4, 32.8], [35.1, 50.1, 31.1],
        [43.9, 52.7, 9.3], [-52.1, 28.6, 3.8], [-51.4, 26.7, 24.7],
        [-39.7, 25.3, 44.7], [-22.1, 26.8, 54.9], [0, 26.8, 60.6],
        [23.6, 28.2, 55.6], [41.9, 27.5, 43.9], [52.9, 28.7, 25.2],
        [53.2, 28.4, 3.1], [-59.2, 3.4, -2.1], [-59.1, 3, 26.1],
        [-45.5, 2.4, 51.3], [-24.7, 0.3, 66.4], [1, 1, 72.8],
        [26.1, 3.2, 66], [47.5, 4.6, 49.7], [60.5, 4.9, 25.5],
        [60.2, 4.7, -2.8], [-65.8, -17.8, -2.9], [-63.6, -18.9, 25.8],
        [-49.1, -20.7, 53.2], [-25.1, -22.5, 70.1], [0.8, -21.9, 77.4],
        [26.7, -20.9, 69.5], [50.3, -18.8, 53], [65.2, -18, 26.4],
        [67.4, -18.5, -3.4], [-63.6, -44.7, -4], [-61.8, -46.2, 22.5],
        [-46.9, -47.7, 49.7], [-24, -49.1, 66.1], [0.7, -47.9, 72.6],
        [25.8, -47.1, 66], [49.5, -45.5, 50.7], [62.9, -44.6, 24.4],
        [64.6, -45.4, -3.7], [-55.9, -64.8, 0], [-52.7, -67.1, 19.9],
        [-41.4, -67.8, 42.4], [-21.6, -71.3, 52.6], [0.7, -69.3, 56.9],
        [24.4, -69.9, 53.5], [44.2, -65.8, 42.7], [54.4, -65.3, 20.2],
        [56.4, -64.4, 0.1], [-44, -81.7, 1.6], [-33.3, -84.3, 26.5],
        [0, -87.9, 33.5], [35.2, -82.6, 26.1], [43.3, -82, 0.7],
        [-25.8, -93.3, 7.7], [0.3, -97.1, 8.7], [25, -95.2, 6.2]
    ]

    # 步骤1：过滤全0节点（核心修改）
    filtered_mat, non_zero_idx = filter_zero_nodes(data_mat)
    if len(non_zero_idx) == 0:  # 无任何非0节点，直接返回
        print("警告：所有节点连接度均为0，无节点可显示！")
        return

    # 步骤2：过滤节点坐标、颜色（只保留非全0节点）
    filtered_position = [data_position[i] for i in non_zero_idx]
    node_color_list = ['#ED7B61'] * len(filtered_position)

    # 步骤3：计算过滤后节点的动态大小
    node_size = get_node_size(filtered_mat, min_size=50, max_size=500)
    # 步骤4：初始化画布并绘图
    figure1 = pl.figure(figsize=(12, 6))
    plotting.plot_connectome(
        adjacency_matrix=filtered_mat,  # 过滤后的邻接矩阵
        node_coords=filtered_position,  # 过滤后的节点坐标
        node_color=node_color_list,  # 过滤后的节点颜色
        colorbar=False,
        #edge_cmap='rainbow',
        edge_threshold=0.0,
        node_size=230,  # 过滤后节点的动态大小
        alpha=0.9,
        display_mode='z',
        figure=figure1,
        node_kwargs={
            'alpha': 0.9,  # 节点透明度90%
            'edgecolors': '#F49600',  # 节点黑色边框C5DFF4
            'linewidths': 1.5  # 节点边框粗细1.5
        },
        # 边定制
        #edge_threshold=0.3,  # 仅显示强度>0.3的边
        edge_cmap=bwo_cmap,  # 边的配色映射（蓝-白-红）
        edge_vmin=-1, edge_vmax=1,  # 配色范围
        edge_kwargs={
            'linewidth': 2,  # 边的粗细2
            'alpha': 1,  # 边的透明度70%
            # 'color': '#F97744'  # 若要固定颜色，取消注释（覆盖cmap）
        },
    )
    pl.savefig('C:/Users/Hu/Desktop/研三/论文修改1/连接度/a6.svg', dpi=600)  # 可选：保存图片
    plotting.show()


# ---------------------- 6. 主流程调用 ----------------------
# 截取ERP数据段
erp1 = erp[:, 1000:1300]
erp2 = erp[:, 2300:2600]
erp3 = erp[:, 3000:3300]
erp4 = erp[:, 3400:3700]
erp5 = erp[:, 4000:4300]
erp6 = erp[:, 4700:5000]

# 计算邻接矩阵（阈值0.91）
threshold = 0.9
func_matrix1 = func(erp1, threshold)
func_matrix2 = func(erp2, threshold)
func_matrix3 = func(erp3, threshold)
func_matrix4 = func(erp4, threshold)
func_matrix5 = func(erp5, threshold)
func_matrix6 = func(erp6, threshold)

arr1 = np.where(func_matrix1 != 0, 1, 0)
arr2 = np.where(func_matrix2 != 0, 1, 0)
arr3 = np.where(func_matrix3 != 0, 1, 0)
arr4 = np.where(func_matrix4 != 0, 1, 0)
arr5 = np.where(func_matrix5 != 0, 1, 0)
arr6 = np.where(func_matrix6 != 0, 1, 0)

a2=arr2-arr1
a3=arr3-arr1
a4=arr4-arr1
a5=arr5-arr1
a6=arr6-arr1

# 绘制连接图（自动过滤全0节点）
node_plot(a6)

pass