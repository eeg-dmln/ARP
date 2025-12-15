import mne
from matplotlib import pyplot as plt
import numpy as np
import torch
from scipy.io import loadmat
from scipy.stats import pearsonr, spearmanr


data_clean=loadmat('E:\erp_刘栋梁\data\90201\out\提插结果\data_clean.mat')
data_cl = data_clean['data_clean']
ERP_channel=loadmat('E:\erp_刘栋梁\data\90201\out\提插结果\ERP_channel.mat')
erp = ERP_channel['ERP_channel']

ch_names = ['Fp1','Fpz','Fp2','AF7','AF3','AF4','AF8','F7','F5','F3','F1','Fz','F2','F4','F6','F8','FT7','FC5','FC3','FC1','FCz','FC2','FC4','FC6','FT8','T7','C5','C3','C1','Cz','C2','C4','C6','T8','TP7','CP5','CP3','CP1','CPz','CP2','CP4','CP6','TP8','P7','P5','P3','P1','Pz','P2','P4','P6','P8','PO7','PO3','POz','PO4','PO8','O1','Oz','O2']



####计算距离矩阵###############################
from scipy.spatial.distance import pdist, squareform
from mne.channels import make_standard_montage
import matplotlib.pyplot as plt
# 加载10-20电极球面坐标
montage = make_standard_montage('standard_1020')
positions = np.array([montage.get_positions()['ch_pos'][ch] for ch in montage.ch_names])
# 转换为毫米坐标（假设半径90mm）
R = 90
coords_mm = positions * R
# 计算欧氏距离矩阵
dist_matrix = squareform(pdist(coords_mm, 'euclidean'))
ch_names_custom = ['Fp1','Fpz','Fp2','AF7','AF3','AF4','AF8','F7','F5','F3','F1','Fz','F2','F4','F6','F8','FT7','FC5','FC3','FC1','FCz','FC2','FC4','FC6','FT8','T7','C5','C3','C1','Cz','C2','C4','C6','T8','TP7','CP5','CP3','CP1','CPz','CP2','CP4','CP6','TP8','P7','P5','P3','P1','Pz','P2','P4','P6','P8','PO7','PO3','POz','PO4','PO8','O1','Oz','O2']
indices = [montage.ch_names.index(name) for name in ch_names_custom]
dist_matrix_custom = dist_matrix[np.ix_(indices, indices)]
###################################################################################



def func(erp,threshold):
    N = 60  # 节点数量
    # 初始化邻接矩阵
    adj_matrix = np.zeros((N, N))
    # 计算相关性并填充邻接矩阵
    for i in range(N):
        for j in range(N):
            if i != j:
                corr, _ = stats.pearsonr(erp[i], erp[j])
                adj_matrix[i, j] = corr
    # 阈值化（例如，保留相关性大于0.5的连接）
    adj_matrix[adj_matrix < threshold] = 0

    # plt.figure(figsize=(10, 8))
    # plt.imshow(adj_matrix)
    # plt.show()
    # plt.colorbar(label='Correlation')
    # non_zero_count = np.count_nonzero(adj_matrix)
    # return non_zero_count/2
    return adj_matrix








import scipy.stats as stats



#分窗口画功能连接矩阵
erp1=erp[:,1000:1300]
erp2=erp[:,2300:2600]
erp3=erp[:,3000:3300]
erp4=erp[:,3400:3700]
erp5=erp[:,4000:4300]
erp6=erp[:,4700:5000]



threshold=0.65
func_matrix=func(erp1,threshold)
# func(erp1,threshold)
# plt.savefig(f'C://Users//Hu//Desktop//研二//研二下//科研//新建文件夹//前150后150//Nfunc1_{threshold}_new.svg')
# func(erp2,threshold)
# plt.savefig(f'C://Users//Hu//Desktop//研二//研二下//科研//新建文件夹//前150后150//Nfunc2_{threshold}_new.svg')
# func(erp3,threshold)
# plt.savefig(f'C://Users//Hu//Desktop//研二//研二下//科研//新建文件夹//前150后150//Nfunc3_{threshold}_new.svg')
# func(erp4,threshold)
# plt.savefig(f'C://Users//Hu//Desktop//研二//研二下//科研//新建文件夹//前150后150//Nfunc4_{threshold}_new.svg')
# func(erp5,threshold)
# plt.savefig(f'C://Users//Hu//Desktop//研二//研二下//科研//新建文件夹//前150后150//Nfunc5_{threshold}_new.svg')
# func(erp6,threshold)
# plt.savefig(f'C://Users//Hu//Desktop//研二//研二下//科研//新建文件夹//前150后150//Nfunc6_{threshold}_new.svg')
# plt.show()

##############计算脑区连接强度与脑区之间距离之间的相关性统计################
###################
idx = np.tril_indices_from(func_matrix, k=-1)
func_values = func_matrix[idx]
distance_values = dist_matrix_custom[idx]

# 创建布尔掩码，标记 func_values 中非零的位置
non_zero_mask = func_values != 0

# 应用掩码过滤数据
func_values_filtered = func_values[non_zero_mask]
distance_values_filtered = distance_values[non_zero_mask]


pearson_r, pearson_p = pearsonr(func_values_filtered , distance_values_filtered )#r相关性，p显著性
spearman_rho, spearman_p = spearmanr(func_values_filtered , distance_values_filtered )
##使用分箱拟合数据
bins = np.linspace(0, np.max(distance_values_filtered ), 8)  # 分10箱
bin_centers = (bins[:-1] + bins[1:]) / 2
bin_means = [np.mean(func_values_filtered [(distance_values_filtered >= bins[i]) & (distance_values_filtered < bins[i+1])])
             for i in range(len(bins)-1)]

#plt.figure(figsize=(10, 4))
#plt.subplot(121)
plt.figure()
fig, ax = plt.subplots()
plt.scatter(distance_values_filtered, func_values_filtered , alpha=0.5, s=20,color='black')
plt.plot(bin_centers, bin_means, 'black', lw=3)
# plt.xlabel('Distance (mm)')
# plt.ylabel('FC Strength')
# plt.title(f'Pearson r={pearson_r:.2f}, p={pearson_p:.1e}')

ax.spines[['top', 'right']].set_visible(False)
ax.set_xticks([])  # 隐藏X轴刻度
ax.set_yticks([])  # 隐藏Y轴刻度
plt.savefig('C://Users//Hu//Desktop//研二//研二下//科研//新建文件夹//距离——连接度.svg')
# plt.axis('off')
plt.show()

# plt.subplot(122)
# plt.plot(bin_centers, bin_means, 'o-')
# plt.xlabel('Distance (mm)')
# plt.ylabel('Mean FC')
# plt.title('Distance Decay')
# plt.tight_layout()
# plt.show()

#############################
##############################################################







xzhou = [round(i * 0.1, 1) for i in range(101)]
connected_sides_6=[]
for i in np.arange(0,1.01,0.01):
    connected_sides_6.append(func(erp6,i))

plt.figure()
plt.bar(xzhou, connected_sides_6, width=0.08)
# 隐藏x轴和y轴
ax = plt.gca()  # 获取当前坐标轴
ax.set_xticks([])  # 隐藏x轴刻度
ax.set_yticks([])  # 隐藏y轴刻度
# ax.spines['top'].set_visible(False)  # 隐藏上边框
# ax.spines['right'].set_visible(False)  # 隐藏右边框
# ax.spines['bottom'].set_visible(False)  # 隐藏下边框
# ax.spines['left'].set_visible(False)  # 隐藏左边框
plt.show()


# 假设我们有N个节点的ERP时间序列数据，每个时间序列长度为T

# N = 60 # 节点数量
# # 初始化邻接矩阵
# adj_matrix = np.zeros((N, N))
# # 计算相关性并填充邻接矩阵
# for i in range(N):
#     for j in range(N):
#         if i != j:
#             corr, _ = stats.pearsonr(erp[i], erp[j])
#             adj_matrix[i, j] = corr
#
# # 阈值化（例如，保留相关性大于0.5的连接）
# threshold = 0
# adj_matrix[adj_matrix < threshold] = 0
#
# plt.figure(figsize=(10, 8))
# plt.imshow(adj_matrix)
# plt.colorbar(label='Correlation')
# plt.title('Functional Connectivity Matrix')
# plt.xlabel('Channels')
# plt.ylabel('Channels')
# plt.show()
# non_zero_count = np.count_nonzero(adj_matrix)

# 计算出度 (行求和)
matrix=func(erp6,threshold)
in_degree = np.sum(matrix, axis=0)
out_degree = np.sum(matrix, axis=1)
total_degree = in_degree + out_degree

#连接度高的点
ES_ARRAY=np.array(total_degree)
montage = mne.channels.make_standard_montage('standard_1020')
montage.ch_names = ch_names
info = mne.create_info(ch_names=ch_names, sfreq=1000, ch_types='eeg')
erp_norm=np.array(ES_ARRAY.reshape(60,1))
evoked1 = mne.EvokedArray(erp_norm, info)
montage = mne.channels.make_standard_montage('standard_1020')
evoked1.set_montage(montage)
evoked1.plot_topomap(ch_type='eeg', colorbar=True,show=False)
plt.savefig('C://Users//Hu//Desktop//研二//研二下//科研//新建文件夹//连接度——6.svg')
plt.show()









import numpy as np
import holoviews as hv
from holoviews import opts
import pandas as pd

# 启用 holoviews 的 Bokeh 后端
hv.extension('bokeh')

df = pd.DataFrame(adj_matrix, columns=[f"Node {i}" for i in range(60)], index=[f"Node {i}" for i in range(60)])

# 将数据转换为适合绘制弦图的格式
stacked_df = df.stack().reset_index()  # 将矩阵堆叠为长格式
stacked_df.columns = ['source', 'target', 'value']  # 重命名列名
chord_data = hv.Dataset(stacked_df, ['source', 'target'], 'value')

# 绘制弦图
chord = hv.Chord(chord_data)

# 设置弦图样式
chord.opts(
    opts.Chord(
        cmap='Category20',  # 颜色映射
        edge_cmap='Category20',  # 边颜色映射
        edge_color=hv.dim('level_0').str(),  # 边颜色
        labels='index',  # 显示节点标签
        node_color=hv.dim('index').str(),  # 节点颜色
        width=800,  # 图像宽度
        height=800,  # 图像高度
        title="Chord Diagram of Node Connections"
    )
)
# 显示弦图
hv.save(chord, 'E:\erp_刘栋梁\data\90201\out\提插结果//xian.html')  # 保存为 HTML 文件





import numpy as np
import holoviews as hv
from holoviews import opts
import pandas as pd

# 启用 holoviews 的 Bokeh 后端
hv.extension('bokeh')

# 假设你有一个 60×60 的邻接矩阵
# 这里生成一个随机的 60×60 矩阵作为示例
np.random.seed(42)
adj_matrix = np.random.rand(60, 60)  # 60×60 的随机矩阵

# 将数据转换为 Pandas DataFrame
df = pd.DataFrame(adj_matrix, columns=[f"Node {i}" for i in range(60)], index=[f"Node {i}" for i in range(60)])

# 将数据转换为适合绘制弦图的格式
stacked_df = df.stack().reset_index()  # 将矩阵堆叠为长格式
stacked_df.columns = ['source', 'target', 'value']  # 重命名列名

# 创建 HoloViews Dataset
chord_data = hv.Dataset(stacked_df, ['source', 'target'], 'value')

# 绘制弦图
chord = hv.Chord(chord_data)

# 设置弦图样式
chord.opts(
    opts.Chord(
        cmap='Category20',  # 颜色映射
        edge_cmap='Category20',  # 边颜色映射
        edge_color=hv.dim('source').str(),  # 边颜色
        labels='index',  # 显示节点标签
        node_color=hv.dim('index').str(),  # 节点颜色
        width=800,  # 图像宽度
        height=800,  # 图像高度
        title="Chord Diagram of Node Connections"
    )
)
hv.save(chord,'E:\erp_刘栋梁\data\90201\out\提插结果//xian1.html' )