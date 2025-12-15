import mne
from matplotlib import pyplot as plt
import numpy as np
import torch
from scipy.io import loadmat
raw = mne.io.read_raw_bdf('E:\erp_刘栋梁\data//090201//data.bdf')
data1=raw.get_data()
ch_names = ['Fp1','Fpz','Fp2','AF7','AF3','AF4','AF8','F7','F5','F3','F1','Fz','F2','F4','F6','F8','FT7','FC5','FC3','FC1','FCz','FC2','FC4','FC6','FT8','T7','C5','C3','C1','Cz','C2','C4','C6','T8','TP7','CP5','CP3','CP1','CPz','CP2','CP4','CP6','TP8','P7','P5','P3','P1','Pz','P2','P4','P6','P8','PO7','PO3','POz','PO4','PO8','O1','Oz','O2']

ch_types = ['eeg' for i in range(len(ch_names))]
info = mne.create_info(ch_names, 1000, ch_types)
data_clean=loadmat('E:\erp_刘栋梁\data\90201\out\提插结果\data_clean.mat')
data1 = data_clean['data_clean']
raw= mne.io.RawArray(data1, info)

plt.figure(figsize=(30,6))
plt.plot(data1[6][3000:27000:50],color='black',linewidth=8)
plt.axis('off')
#plt.savefig('C://Users//Hu//Desktop//前半段6.svg')
plt.show()
pass



evt = mne.io.read_raw_bdf('E:\erp_刘栋梁\data//090201//evt.bdf')
ch_names = ['Fp1','Fpz','Fp2','AF7','AF3','AF4','AF8','F7','F5','F3','F1','Fz','F2','F4','F6','F8','FT7','FC5','FC3','FC1','FCz','FC2','FC4','FC6','FT8','T7','C5','C3','C1','Cz','C2','C4','C6','T8','TP7','CP5','CP3','CP1','CPz','CP2','CP4','CP6','TP8','P7','P5','P3','P1','Pz','P2','P4','P6','P8','PO7','PO3','POz','PO4','PO8','O1','Oz','O2']
ERP_channel=loadmat('E:\erp_刘栋梁\data\90201\out\提插结果\ERP_channel.mat')
finnal = loadmat('E:\erp_刘栋梁\data\90201\out\提插结果//finalT90201.mat')
fs=1000


# for i in range(6):
#     plt.subplot(60,1,i+1)
#     plt.plot(data1[i][:3000],color="blue")
#     plt.axis('off')
# #plt.savefig('C://Users//Hu//Desktop//zzz.svg')
# plt.show()
# plt.figure()
# plt.plot(data_mean)
# plt.axis('off')
# plt.show()
data2 = data1[0]
chunk_size = 8001
chunks = [data2[i+3000:i + chunk_size] for i in range(0, len(data2), chunk_size)]
chunks_array = np.array(chunks)
data_mean = np.mean(chunks_array, axis=0)

chunks_shiyi=chunks[12:15]
plt.figure()
i=0
for chunk in chunks_shiyi:
    #plt.figure()
    plt.plot(chunk[::50], alpha=1, color='grey',linewidth=0.8)
    #plt.savefig(fr'C://Users//Hu//Desktop//研二//研二上//毕业设计//{i}.svg')
    #plt.show()
    i+=1
plt.plot(data_mean[::50],alpha=1,color='blue',linewidth=2)
ax = plt.gca()
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(True)
ax.spines['bottom'].set_visible(True)
plt.xticks([])
plt.yticks([])
plt.axis('off')
#plt.text(5000, 50, 'Label', ha='right', va='top',fontsize=20)
plt.savefig('C://Users//Hu//Desktop//示意图.svg')
plt.show()


plt.figure()
i=0
for chunk in chunks:
    #plt.figure()
    plt.plot(chunk, alpha=0.5, color='grey',linewidth=0.5)
    #plt.savefig(fr'C://Users//Hu//Desktop//研二//研二上//毕业设计//{i}.svg')
    #plt.show()
    i+=1
plt.plot(data_mean,alpha=1,color='blue',linewidth=2)
ax = plt.gca()
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(True)
ax.spines['bottom'].set_visible(True)
plt.xticks([])
plt.yticks([])
plt.axis('off')
#plt.text(5000, 50, 'Label', ha='right', va='top',fontsize=20)
#plt.savefig('C://Users//Hu//Desktop//示意图.svg')
plt.show()

pass

shiyi=[1,2,38,39,47,51,25,33,57,58,59]
shiyi1=[25]
for i in shiyi:
    data2 = data1[i]
    ch_name = ch_names[i]
    chunks = [data2[i + 3000:i + chunk_size] for i in range(0, len(data2), chunk_size)]
    chunks_array = np.array(chunks)
    data_mean = np.mean(chunks_array, axis=0)
    plt.figure()
    for chunk in chunks:
        plt.plot(chunk, alpha=0.5, color='grey',linewidth=0.3)
    plt.plot(data_mean, alpha=0.8, color='blue',linewidth=2)
    ax = plt.gca()
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(True)
    ax.spines['bottom'].set_visible(True)
   # plt.xlim(0,5000)
    #plt.ylim()
    #plt.xticks([0,1000,2000,3000,4000,5000],[-1000,0,1000,2000,3000,4000])
    # plt.xticks([])
    # plt.yticks([0], ['0'])
    plt.axis('on')
    plt.title(fr'{ch_name}')
    #plt.text(1, 1, fr'{ch_name}', ha='right', va='top', transform=ax.transAxes, fontsize=20)
    #plt.savefig(fr'C://Users//Hu//Desktop//研二//研二下//科研//新建文件夹//{ch_name}.svg')
    plt.show()
pass