from pathlib import Path
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[3]
DATA=ROOT/"Maxwell/Manual/Results"; FIG=ROOT/"Documentation/Figures"
FIG.mkdir(parents=True,exist_ok=True)
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"axes.spines.top":False,"axes.spines.right":False,"svg.fonttype":"path","svg.hashsalt":"ELK516"})
d=pd.read_csv(DATA/"Br_Airgap_OCC.csv")
nom=pd.read_csv(DATA/"Br_Airgap_NoLoad.csv")
tau=.330; L=.372857143; kw=.951436445; N=240; f=50
def spec(y):
    y=np.asarray(y)
    if len(y)!=3601 or not np.isclose(y[0],y[-1],atol=1e-6):
        raise ValueError('Expected a complete 3601-point air-gap circle with repeated endpoint')
    y=y[:-1]
    A=2*np.abs(np.fft.rfft(y))/len(y)
    A[0]/=2
    A[-1]/=2
    b=A[12]
    thd=100*np.sqrt(np.sum(A[1:]**2)-b*b+A[-1]**2)/b if b else np.nan
    return A,thd
rows=[]
for I,g in d.groupby(d.columns[0]):
    a,thd=spec(g.iloc[:,2]); b=a[12]
    phi=2/np.pi*tau*L*b
    E=np.sqrt(3)*4.44*f*N*kw*phi
    rows.append((I,b,phi,E,thd))
occ=pd.DataFrame(rows,columns=['field_current_A','B1_peak_T','phi1_Wb','E_LL1_rms_V','spatial_THD_percent'])
occ.to_csv(DATA/"OCC_Summary.csv",index=False)
a,thd=spec(nom.iloc[:,1])
fig,axs=plt.subplots(2,1,figsize=(7.1,4.8),layout="constrained")
x=nom.iloc[:,0].to_numpy(); y=nom.iloc[:,1].to_numpy(); ang=360*x/x[-1]
axs[0].plot(ang,y,color="#24567a",lw=.85);axs[0].set(xlabel="Mekanik açı (°)",ylabel="$B_r$ (T)",xlim=(0,360),xticks=np.arange(0,361,60))
sel=ang<=30.01
axs[1].plot(ang[sel],y[sel],lw=1.1,color="#24567a",label="Maxwell")
coef=np.fft.rfft(y[:-1])[12]*2/len(y[:-1]); fundamental=np.real(coef*np.exp(1j*12*np.deg2rad(ang)))
axs[1].plot(ang[sel],fundamental[sel],color="#a06a26",ls="--",lw=1.2,label="Temel bileşen")
axs[1].set(xlabel="Mekanik açı (°)",ylabel="$B_r$ (T)",xlim=(0,30),xticks=np.arange(0,31,5))
axs[1].legend(loc="lower right",frameon=False)
for ax in axs: ax.grid(alpha=.22)
fig.savefig(FIG/"manual_br_actual.svg",metadata={"Date":None});plt.close(fig)
fig,ax=plt.subplots(figsize=(7.1,3.1),layout="constrained")
# Selected multiples of 12 pole pairs.
orders=np.array([1,3,5,7,9,14,16,18,29,31,59,61]); pct=100*a[orders*12]/a[12]
pd.DataFrame({'mechanical_order':12*orders,'electrical_order':orders,'amplitude_T':a[12*orders],'percent_of_fundamental':pct}).to_csv(DATA/'Br_Airgap_NoLoad_Harmonics.csv',index=False)
ax.bar(np.arange(len(orders)),pct,width=.8,color=["#24567a" if n==1 else "#a06a26" if n in [14,16,29,31,59,61] else "#7192a5" for n in orders])
ax.set(xlabel="Elektriksel harmonik derecesi",ylabel="$B_n/B_1$ (%)",xticks=np.arange(len(orders)),xticklabels=orders,ylim=(0,110));ax.tick_params(axis='x',labelsize=8);ax.grid(axis="y",alpha=.22)
fig.savefig(FIG/"manual_br_fft.svg",metadata={"Date":None});plt.close(fig)
fig,ax=plt.subplots(figsize=(7.1,3.7),layout="constrained")
I=occ.field_current_A;E=occ.E_LL1_rms_V/1000
if not (np.all(np.diff(E)>0) and E.min()<=6.3<=E.max()):
    raise ValueError('OCC must be increasing and bracket 6.3 kV')
If0=float(np.interp(6.3,E,I))
import json
phi1=2/np.pi*tau*L*a[12]
phase=4.44*f*N*kw*phi1
line=np.sqrt(3)*phase
analysis=dict(source='Br_Airgap_NoLoad.csv and Br_Airgap_OCC.csv', samples=len(y),fft_samples=len(y)-1,
    circumference_m=x[-1],field_current_A=56.78146,zero_crossings=int(np.count_nonzero(np.diff(np.signbit(y)))),
    Br_min_T=y[:-1].min(),Br_max_T=y[:-1].max(),Br_mean_T=y[:-1].mean(),Br_rms_T=np.sqrt(np.mean(y[:-1]**2)),
    B1_peak_T=a[12],spatial_THD_percent=thd,pole_pitch_reference_m=tau,effective_length_m=L,
    turns_series_per_phase_path=N,winding_factor=kw,frequency_Hz=f,phi1_Wb=phi1,E_phase_rms_V=phase,
    E_LL1_rms_V=line,error_vs_6300_percent=100*(line/6300-1),OCC_interpolated_6300V_A=If0,
    limitations=['cast steel BH extrapolation','local mesh sensitivity not confirmed',
    'analytical winding factor and effective length assumed','not transient terminal voltage'])
(DATA/'Br_Airgap_NoLoad_Analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
ax.plot(I,E,"o-",color="#24567a",label="Maxwell alanlarından hesaplanan EMK",markersize=4)
ax.scatter([56.78146],[6.3],marker="D",s=36,color="#a06a26",label="Analitik referans",zorder=5)
ax.axhline(6.3,color="#777",ls="--",lw=.8)
ax.plot([If0,If0],[0,6.3],ls=":",color="#777");ax.scatter([If0],[6.3],facecolors="white",edgecolors="#24567a",zorder=6)
ax.annotate(f"{If0:.2f} A",xy=(If0,6.3),xytext=(32,7.15),arrowprops={"arrowstyle":"-","color":"#777"})
ax.set(xlabel="Rotor uyartım akımı (A)",ylabel="Temel hat EMK (kV RMS)",xlim=(0,83),ylim=(0,8.6));ax.grid(alpha=.22);ax.legend(loc="lower right",frameon=False,fontsize=8)
fig.savefig(FIG/"manual_occ_actual.svg",metadata={"Date":None});plt.close(fig)
print(occ.to_string(index=False)); print("I0",If0)
