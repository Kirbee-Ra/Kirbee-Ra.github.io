"""정상상태 해석용 정성 도식. 설계값·측정값을 나타내지 않습니다.

근거: Erickson & Maksimovic 3판 §§2.2, 2.5, 5.1–5.2, 10.5.1;
Choi 2판 §§2.4.1.3, 2.4.3.1–2.4.3.2.
리플 표기: 모든 Delta는 최댓값-최솟값, 즉 첨두간 값입니다.
SVG 글자는 경로로 저장해 외부 환경에서 한글 표시를 유지합니다.
"""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from PIL import Image, ImageOps, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'figures'
OUT.mkdir(parents=True, exist_ok=True)
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
fm.fontManager.addfont(FONT)
plt.rcParams.update({
    'font.family': fm.FontProperties(fname=FONT).get_name(),
    'font.size': 12, 'axes.titlesize': 15, 'axes.labelsize': 12,
    'mathtext.fontset': 'stix', 'svg.fonttype': 'path',
    'axes.spines.top': False, 'axes.spines.right': False,
    'figure.facecolor': 'white', 'axes.facecolor': 'white',
    'savefig.facecolor': 'white', 'axes.unicode_minus': False,
})
BLUE, ORANGE, GREEN = '#176C95', '#D57736', '#348F83'
INK, GREY, PALE = '#223B4E', '#7A8C99', '#EAF3F7'
T = np.linspace(0, 1, 1601)
CURRENT = np.where(T <= .5, -1 + 4*T, 3 - 4*T)
INTEGRAL = np.where(T <= .5, -T + 2*T*T, 3*T - 2*T*T - 1)
MANIFEST = []

def title(fig, text, subtitle=None):
    fig.suptitle(text, x=.065, y=.975, ha='left', color=INK,
                 fontsize=20, fontweight='bold')
    if subtitle:
        fig.text(.065,.885,subtitle,ha='left',va='top',color=GREY,fontsize=11)

def foot(fig, text):
    fig.text(.065,.025,text,fontsize=9,color=GREY,ha='left')

def axis(ax, ylabel=None):
    ax.spines[['top','right']].set_visible(False)
    ax.spines[['left','bottom']].set_color('#BCCAD3')
    ax.tick_params(colors=GREY, length=3)
    ax.set_yticks([])
    if ylabel: ax.set_ylabel(ylabel,rotation=0,labelpad=28,color=INK,va='center')

def ts_ticks(ax, quarter=False):
    vals=[0,.25,.5,.75,1] if quarter else [0,.5,1]
    labels=['0',r'$T_s/4$',r'$T_s/2$',r'$3T_s/4$',r'$T_s$'] if quarter else ['0',r'$T_s/2$',r'$T_s$']
    ax.set_xticks(vals,labels)
    ax.set_xlim(0,1)

def pp(ax,x,y0,y1,label,color=ORANGE,dx=.02):
    ax.annotate('',xy=(x,y1),xytext=(x,y0),
                arrowprops=dict(arrowstyle='<->',color=color,lw=1.8))
    ax.text(x+dx,(y0+y1)/2,label,color=color,va='center',fontsize=14)

def save(fig, filename, caption, source):
    png=OUT/f'{filename}.png'; svg=OUT/f'{filename}.svg'
    fig.savefig(png,dpi=180)
    fig.savefig(svg)
    # SVG 경로의 줄 끝 공백만 제거하며 도형 좌표와 글자 경로는 유지합니다.
    svg.write_text('\n'.join(line.rstrip() for line in svg.read_text(encoding='utf-8').splitlines())+'\n', encoding='utf-8')
    plt.close(fig)
    MANIFEST.append(dict(file=filename,caption=caption,source=source))

# 주기적 정상상태: 기동 응답은 특정 회로의 시뮬레이션이 아닌 정성 예시입니다.
fig,axs=plt.subplots(2,1,figsize=(10.5,5.8),sharex=True)
title(fig,'주기적 정상상태','주기 안에서는 변해도, 같은 위상의 시작값과 끝값은 반복됩니다.')
t=np.linspace(0,7,2801); u=t%1
tri=1-4*np.abs(u-.5)
settle=np.clip(t/3.5,0,1)
ix=.65*settle+.08*tri*np.minimum(t/.6,1)
vx=.75*np.minimum(t/4,1)+.018*np.sin(2*np.pi*t)*np.minimum(t,1)
for ax,y,lab in zip(axs,[ix,vx],[r'$i_L(t)$',r'$v_C(t)$']):
    ax.plot(t,y,color=BLUE,lw=2)
    ax.axvspan(4,7,color=GREEN,alpha=.07)
    for k in range(8): ax.axvline(k,color=GREY,lw=.7,alpha=.3)
    axis(ax,lab)
    ax.set_ylim(-.14,1.03)
axs[0].text(.4,.9,'기동 과도',color=ORANGE)
axs[0].text(4.25,.9,'주기적 정상상태',color=GREEN)
for ax,y,eq in zip(axs,[ix,vx],[r'$i_L(6T_s)=i_L(5T_s)$',r'$v_C(6T_s)=v_C(5T_s)$']):
    inds=[np.argmin(abs(t-k)) for k in [5,6]]
    ax.scatter([5,6],y[inds],color=GREEN,s=38,zorder=4)
    ax.annotate(eq,xy=(5.5,y[inds[0]]),xytext=(4.3,.05),
                arrowprops=dict(arrowstyle='->',color=GREEN),color=GREEN)
axs[-1].set_xticks(range(8),['0']+[fr'${k}T_s$' if k>1 else r'$T_s$' for k in range(1,8)])
axs[-1].set_xlim(0,7)
fig.subplots_adjust(left=.13,right=.96,bottom=.14,top=.82,hspace=.2)
foot(fig,'정성 파형 · 축의 높이와 과도 시간은 실제 설계값이 아닙니다.  |  E §2.2')
save(fig,'ss_01_periodic','기동 과도와 주기적 정상상태의 구분.','E §2.2, 인쇄 22–24쪽')

# Delta x는 전체 첨두간 폭. 대칭 예시에서만 위·아래 편차가 절반입니다.
fig,ax=plt.subplots(figsize=(10.5,5.5))
title(fig,'파형과 리플의 표기','이 문서에서 Δx는 항상 첨두간 값입니다.')
t=np.linspace(0,2,1001); y=2+.5*(1-4*abs((t%1)-.5))
ax.plot(t,y,color=BLUE,lw=2.6,label=r'$x(t)$')
for value,lab in [(2.5,r'$x_{\max}$'),(2,r'$X=\langle x\rangle$'),(1.5,r'$x_{\min}$')]:
    ax.axhline(value,color=GREY,lw=1,ls='--')
    ax.text(-.08,value,lab,ha='right',va='center',color=INK,fontsize=14)
pp(ax,2.08,1.5,2.5,r'$\Delta x$')
pp(ax,.76,2,2.5,r'$\Delta x/2$',color=GREEN)
ax.text(.96,2.83,r'$\Delta x=x_{\max}-x_{\min}$',color=ORANGE,ha='center',fontsize=18)
ax.text(.12,1.15,'평균을 중심으로 대칭인 삼각파 예시',color=GREY)
axis(ax);ax.spines['left'].set_visible(False)
ax.set_ylim(.95,3.0);ax.set_xlim(-.02,2.42)
ax.set_xticks([0,1,2],['0',r'$T_s$',r'$2T_s$'])
fig.subplots_adjust(left=.17,right=.96,bottom=.15,top=.81)
foot(fig,'표기 정의 · 비대칭 파형에서는 평균에서 양·음 피크까지의 차이가 같지 않을 수 있습니다.  |  K §2.4.2')
save(fig,'ss_02_notation','첨두간 리플 Δx와 대칭 파형의 반폭 Δx/2.','K §2.4.2, 식 (2.19)–(2.21), 인쇄 28쪽')

# 구간 구분: 회로도가 아니라 도통 상태를 보여 주는 표형 도식입니다.
fig,ax=plt.subplots(figsize=(10.5,5.7));ax.axis('off')
title(fig,'해석 조건과 스위칭 구간','다이오드 정류형 벅의 DCM을 예로 든 구간 구분입니다.')
ax.set_xlim(0,10);ax.set_ylim(0,5)
conditions=['입력·부하 일정','이상 소자 / 손실 포함 범위','전압 극성·전류 방향 고정']
for x,txt in zip([.1,3.35,6.6],conditions):
    ax.add_patch(FancyBboxPatch((x,4.05),3.05,.65,boxstyle='round,pad=.08',facecolor=PALE,edgecolor='none'))
    ax.text(x+1.525,4.375,txt,ha='center',va='center',fontsize=11,color=INK)
states=[('구간 A','Q 도통','D 차단',BLUE),('구간 B','Q 차단','D 도통',GREEN),('구간 C','Q 차단','D 차단',ORANGE)]
for k,(a,b,c,col) in enumerate(states):
    x=.12+k*3.25
    ax.add_patch(FancyBboxPatch((x,1.38),3,.0+2.15,boxstyle='round,pad=.08',facecolor='white',edgecolor=col,lw=1.5))
    ax.text(x+1.5,3.1,a,color=col,ha='center',fontsize=16,fontweight='bold')
    ax.text(x+1.5,2.45,b,color=INK,ha='center',fontsize=14)
    ax.text(x+1.5,1.85,c,color=INK,ha='center',fontsize=14)
    ax.text(x+1.5,.94,[r'$D_1T_s$',r'$D_2T_s$',r'$D_3T_s$'][k],ha='center',color=col,fontsize=15)
    if k<2: ax.annotate('',xy=(x+3.25,2.5),xytext=(x+3.05,2.5),arrowprops=dict(arrowstyle='->',color=GREY))
ax.text(5,.24,'각 구간의 등가회로에서 vL과 iC를 구한 뒤, 한 주기 전체에 평형 조건 적용',ha='center',color=INK,fontsize=11)
fig.subplots_adjust(left=.06,right=.97,bottom=.1,top=.8)
foot(fig,'구간 길이는 비례도를 나타내지 않습니다. 다른 토폴로지에는 해당 회로의 도통 조건을 적용합니다.  |  E §5.1')
save(fig,'ss_03_intervals','가정과 기준을 고정한 뒤 도통 상태별로 한 주기를 구분.','E §2.2, §5.1, 그림 5.4')

# 전압 면적이 같은 예시. 세로축은 수치 없는 정성 축입니다.
fig,axs=plt.subplots(3,1,figsize=(10.5,7.0),sharex=True)
title(fig,'인덕터의 자속 평형','직류 바이어스가 있어도, 한 주기 후 같은 자속으로 돌아올 수 있습니다.')
d=.4;vl=np.where(T<d,1.5,-1)
ramp=np.where(T<=d,T/d,(1-T)/(1-d))
axs[0].plot([0,d,d,1],[1.5,1.5,-1,-1],color=BLUE,lw=2)
axs[0].fill_between(T,0,vl,where=T<=d,color=BLUE,alpha=.18)
axs[0].fill_between(T,0,vl,where=T>=d,color=ORANGE,alpha=.18)
axs[0].axhline(0,color=GREY,lw=.9)
axs[0].text(.11,.65,'양의 면적',color=BLUE)
axs[0].text(.65,-.65,'음의 면적',color=ORANGE)
axs[0].text(.97,1.55,r'$\int_0^{T_s}v_L(t)\,dt=0$',ha='right',color=INK,fontsize=15)
axs[1].plot(T,1+.5*ramp,color=BLUE,lw=2)
axs[1].axhline(1.25,color=GREY,lw=.8,ls='--')
axs[1].text(.97,1.29,r'$I_L\ne0$',ha='right',color=INK,fontsize=14)
axs[1].scatter([0,1],[1,1],color=GREEN,zorder=4)
axs[2].plot(T,.7+.4*ramp,color=GREEN,lw=2)
axs[2].scatter([0,1],[.7,.7],color=GREEN,zorder=4)
axs[2].text(.96,.91,'같은 시작·끝 자속',ha='right',color=GREEN)
for ax,lab in zip(axs,[r'$v_L(t)$',r'$i_L(t)$',r'$\Phi(t)$']):
    axis(ax,lab);ax.axvline(d,color=GREY,ls=':',lw=1)
axs[0].set_ylim(-1.25,2)
axs[1].set_ylim(0,1.8);axs[2].set_ylim(0,1.35)
for ax in axs[1:]:
    ax.set_yticks([0],['0'])
axs[-1].set_xticks([0,d,1],['0',r'$DT_s$',r'$T_s$']);axs[-1].set_xlim(0,1)
fig.subplots_adjust(left=.14,right=.95,bottom=.13,top=.81,hspace=.24)
foot(fig,'선형 인덕터의 정성 예시 · DC 전류는 필수 조건이 아닙니다. 최대 자속 밀도와 포화는 별도로 확인합니다.  |  E §§2.2, 10.5.1 / K §2.4.1.3')
save(fig,'ss_04_flux_balance','직류 전류가 있는 선형 인덕터의 자속 평형.','E §2.2, §10.5.1; K §2.4.1.3')

# iC의 양·음 면적 및 전류 영교차점의 전압 극값.
fig,axs=plt.subplots(2,1,figsize=(10.5,6.0),sharex=True)
title(fig,'커패시터의 전하 평형','한 주기의 순전하는 0이고, 주기 안에서는 충전과 방전이 반복됩니다.')
axs[0].plot(T,CURRENT,color=BLUE,lw=2.3)
axs[0].fill_between(T,0,CURRENT,where=CURRENT>=0,color=BLUE,alpha=.2)
axs[0].fill_between(T,0,CURRENT,where=CURRENT<=0,color=ORANGE,alpha=.2)
axs[0].axhline(0,color=GREY,lw=.8)
axs[0].text(.44,.32,'충전 전하 q',color=BLUE)
axs[0].text(.83,-.55,'방전',color=ORANGE)
axs[0].text(.97,1.2,r'$\int_0^{T_s}i_C(t)\,dt=0$',ha='right',color=INK,fontsize=15)
v=2+4*INTEGRAL
axs[1].plot(T,v,color=GREEN,lw=2.3)
axs[1].scatter([.25,.75],[1.5,2.5],color=ORANGE,zorder=4)
axs[1].text(.25,1.32,'최솟값',ha='center',color=ORANGE)
axs[1].text(.75,2.64,'최댓값',ha='center',color=ORANGE)
pp(axs[1],.92,1.5,2.5,r'$\Delta v_C$')
for ax,lab in zip(axs,[r'$i_C(t)$',r'$v_C(t)$']):
    axis(ax,lab)
    for x in [.25,.75]: ax.axvline(x,color=GREY,lw=.8,ls=':')
axs[0].set_ylim(-1.2,1.6);axs[1].set_ylim(1.2,2.95)
ts_ticks(axs[-1],True)
fig.subplots_adjust(left=.14,right=.9,bottom=.15,top=.8,hspace=.15)
foot(fig,'이상 커패시터의 정성 파형 · ΔvC는 첨두간 값 · 전압 극값은 iC의 부호가 바뀌는 시점에서 확인합니다.  |  E §2.5 / K §2.4.3.1')
save(fig,'ss_05_charge_balance','커패시터 전류의 면적과 전압 리플의 관계.','E §2.5, 그림 2.26; K §2.4.3.1')

# 근사 가능 여부는 각각의 물리량과 목적에 따라 정합니다.
fig,axs=plt.subplots(1,2,figsize=(10.5,5.3))
title(fig,'소리플 근사의 적용','연속적인 물리량인지와 함께, 직류 성분에 대한 리플 크기를 확인합니다.')
left=2+.07*(1-4*abs(T-.5))
axs[0].plot(T,left,color=BLUE,lw=2.3,label=r'$v_o(t)$')
axs[0].axhline(2,color=ORANGE,lw=1.5,ls='--',label=r'$V_o$')
axs[0].set_ylim(1,3)
axs[0].set_title('출력 전압의 리플이 작을 때',color=BLUE)
axs[0].text(.5,1.35,r'$v_o(t)\approx V_o$',ha='center',color=BLUE,fontsize=18)
axs[0].legend(loc='upper right',frameon=False)
dcm=np.where(T<.25,T/.25,np.where(T<.65,(.65-T)/.4,0))
axs[1].plot(T,dcm,color=BLUE,lw=2.3)
axs[1].axhline(np.trapezoid(dcm,T),color=ORANGE,ls='--',lw=1.5)
axs[1].axvspan(.65,1,color=ORANGE,alpha=.08)
axs[1].set_ylim(-.2,1.6)
axs[1].set_title('DCM 인덕터 전류',color=ORANGE)
axs[1].text(.78,.1,'0 유지 구간',ha='center',color=ORANGE,fontsize=11)
axs[1].text(.5,1.3,'평균값으로 대체하지 않음',ha='center',color=ORANGE,fontsize=12)
for ax in axs: axis(ax);ts_ticks(ax)
fig.subplots_adjust(left=.07,right=.96,bottom=.2,top=.73,wspace=.3)
fig.text(.5,.1,'출력 리플을 구할 때는 그 원인이 되는 인덕터 전류 리플을 유지합니다.',ha='center',color=INK,fontsize=11)
foot(fig,'두 패널의 세로축은 서로 독립인 정성 축입니다.  |  E §§2.2, 2.5, 5.2')
save(fig,'ss_06_small_ripple','작은 출력 전압 리플과 생략할 수 없는 DCM 전류 파형.','E §§2.2, 2.5, 5.2')

# K 식(2.24), (2.28)을 사용해 같은 시간축에서 성분을 합산합니다.
# 크기 비는 가독성을 위한 정성 설정이며 실제 부품값이 아닙니다.
fig,axs=plt.subplots(4,1,figsize=(10.5,8.3),sharex=True)
title(fig,'커패시턴스와 ESR이 만드는 출력 리플','각 성분의 파형을 먼저 합산한 뒤, 전체 파형의 최댓값과 최솟값을 찾습니다.')
vc=4*INTEGRAL; vesr=.4*CURRENT; vo=vc+vesr
labels=[r'$i_C(t)$',r'$v_{C,\mathrm{ripple}}(t)$',r'$v_{\mathrm{ESR}}(t)$',r'$v_{o,\mathrm{ripple}}(t)$']
for ax,y,col,lab in zip(axs,[CURRENT,vc,vesr,vo],[GREY,BLUE,ORANGE,GREEN],labels):
    ax.plot(T,y,color=col,lw=2.4);axis(ax,lab)
    ax.axhline(0,color=GREY,lw=.6,alpha=.5)
    ax.set_ylim(min(y)-.25,max(y)+.32)
    for x in [.5,.75]: ax.axvline(x,color=GREY,lw=.65,ls=':',alpha=.65)
axs[1].text(.02,.38,'충·방전 전하에 따른 성분',color=BLUE,fontsize=11)
axs[2].text(.02,.3,r'$v_{\mathrm{ESR}}(t)=R_C\,i_C(t)$',color=ORANGE,fontsize=14)
axs[3].text(.02,.42,'시간별로 더한 전체 리플',color=GREEN,fontsize=11)
axs[1].scatter([.75],[max(vc)],color=BLUE,zorder=5)
axs[2].scatter([.5],[max(vesr)],color=ORANGE,zorder=5)
axs[3].scatter([T[np.argmax(vo)]],[max(vo)],color=GREEN,zorder=5)
pp(axs[3],.93,min(vo),max(vo),r'$\Delta v_o$')
ts_ticks(axs[-1],True)
fig.subplots_adjust(left=.22,right=.9,bottom=.13,top=.84,hspace=.14)
fig.text(.22,.075,'성분별 피크 시점이 다르므로, 첨두간 크기의 단순 합은 근사입니다.',color=INK,fontsize=11)
foot(fig,'정성 예시 · ESL 제외 · 세로축은 성분별 독립 척도이며 크기 비는 실제 부품값이 아닙니다.  |  K §2.4.3.2, 식 (2.28)–(2.32)')
save(fig,'ss_07_ripple_esr','충·방전 전압, ESR 전압과 전체 출력 리플.','K §2.4.3.2, 식 (2.28)–(2.32), 인쇄 31–32쪽')

# 조건 검증에 따라 앞선 구간·근사를 다시 검토하는 절차입니다.
fig,ax=plt.subplots(figsize=(10.5,6.3));ax.axis('off')
title(fig,'공통 해석 절차와 결과 확인','가정한 도통 상태와 계산한 파형이 일치하는지 마지막에 검증합니다.')
ax.set_xlim(-.8,10.5);ax.set_ylim(-1.15,5.3)
positions=[(0,3.5),(3.6,3.5),(7.2,3.5),(7.2,1.25),(3.6,1.25),(0,1.25)]
texts=[('조건·기준 설정','입력 · 부하 · 손실 · 방향'),('구간별 등가회로','도통 소자 · 전환 조건'),('전압·전류 파형','vL · iC · 적용할 근사'),('평형 조건 적용','각 L의 자속 · 각 C의 전하'),('리플 추정','기울기 · 전하 · ESR'),('결과 검증','주기성 · 도통 모드 · 근사')]
for (x,y),(heading,sub) in zip(positions,texts):
    ax.add_patch(FancyBboxPatch((x,y),2.65,1.25,boxstyle='round,pad=.1',facecolor=PALE,edgecolor=BLUE,lw=1.3))
    ax.text(x+1.325,y+.8,heading,ha='center',color=INK,fontsize=14,fontweight='bold')
    ax.text(x+1.325,y+.32,sub,ha='center',color=GREY,fontsize=10)
connect=[((2.75,4.12),(3.5,4.12)),((6.35,4.12),(7.1,4.12)),((8.525,3.4),(8.525,2.6)),((7.1,1.87),(6.35,1.87)),((3.5,1.87),(2.75,1.87))]
for a,b in connect:ax.add_patch(FancyArrowPatch(a,b,arrowstyle='->',mutation_scale=15,color=BLUE,lw=1.5))
ax.annotate('',xy=(1.325,3.4),xytext=(1.325,2.6),arrowprops=dict(arrowstyle='->',color=ORANGE,lw=1.5))
ax.text(1.48,3,'불일치',color=ORANGE,fontsize=10,va='center')
ax.annotate('',xy=(1.325,.1),xytext=(1.325,1.13),arrowprops=dict(arrowstyle='->',color=GREEN,lw=1.5))
ax.text(1.5,.65,'일치',color=GREEN,va='center',fontsize=10)
ax.add_patch(FancyBboxPatch((0,-.65),4.55,.65,boxstyle='round,pad=.08',facecolor='#E7F3EE',edgecolor='none'))
ax.text(2.275,-.325,'직류 동작점과 리플 확정',ha='center',va='center',color=GREEN,fontsize=13)
fig.subplots_adjust(left=.06,right=.97,bottom=.1,top=.79)
foot(fig,'평형 조건은 주기적 정상상태의 조건이며, 수렴성과 안정도는 별도의 동특성 해석으로 확인합니다.')
save(fig,'ss_08_procedure','해석 가정 설정부터 결과 검증까지의 공통 절차.','E §§2.2–2.5, 5.2의 해석 과정을 종합한 도식')

# 8개 그림을 한눈에 확인하는 검토용 이미지.
thumb_w,thumb_h=1000,800
sheet=Image.new('RGB',(2*thumb_w,4*thumb_h),'#DCE5EA')
for k,row in enumerate(MANIFEST):
    im=Image.open(OUT/f"{row['file']}.png").convert('RGB')
    im.thumbnail((thumb_w-24,thumb_h-24))
    tile=Image.new('RGB',(thumb_w-8,thumb_h-8),'white')
    tile.paste(im,((tile.width-im.width)//2,(tile.height-im.height)//2))
    sheet.paste(tile,((k%2)*thumb_w+4,(k//2)*thumb_h+4))
sheet.save(ROOT/'steady_state_figures_overview.png',optimize=True)
(ROOT/'figures_manifest.json').write_text(json.dumps(MANIFEST,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'figures':len(MANIFEST),'output':str(OUT)},ensure_ascii=False))
