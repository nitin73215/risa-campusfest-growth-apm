from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pathlib import Path
r=Path(__file__).resolve().parents[1]; out=r/'CampusFest_Growth_Strategy_3slides.pdf'
for name,path in [('D','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'),('DB','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')]:pdfmetrics.registerFont(TTFont(name,path))
W,H=960,540;c=canvas.Canvas(str(out),pagesize=(W,H));c.setTitle('CampusFest Growth Strategy | Nitin Kumar');c.setAuthor('Nitin Kumar')
ink='#10243A';mut='#51677A';blue='#1959D1';teal='#087E78';line='#DCE5EF';bg='#F4F7FB';white='#FFFFFF';amber='#A05E12'
def rect(x,y,w,h,fill=white,stroke=None,rad=9):
 c.setFillColor(HexColor(fill));c.setStrokeColor(HexColor(stroke or fill));c.roundRect(x,H-y-h,w,h,rad,fill=1,stroke=bool(stroke))
def text(x,y,s,size=11,color=ink,bold=False):
 c.setFont('DB' if bold else 'D',size);c.setFillColor(HexColor(color));c.drawString(x,H-y-size,s)
def wrap(x,y,s,w,size=11,color=ink,bold=False,leading=None):
 ls=simpleSplit(s,'DB' if bold else 'D',size,w); lead=leading or size*1.33
 for i,l in enumerate(ls):text(x,y+i*lead,l,size,color,bold)
 return y+len(ls)*lead
def start(n,tag,title,sub):
 rect(0,0,W,H,bg,rad=0);rect(0,0,W,100,ink,rad=0);text(28,14,tag,10,'#B7D4F8',True);text(28,31,title,26,white,True);text(28,68,sub,11,'#D6E3F0');text(28,515,'Nitin Kumar  |  Roll No. 22134019  |  IIT BHU  |  Bengaluru  |  Challenge A',9,mut);text(909,515,f'{n}/3',9,mut,True)
def metric(x,y,w,label,big,details):
 rect(x,y,w,96,white,line);text(x+12,y+9,label,10,mut,True);text(x+12,y+27,big,23,blue,True);wrap(x+12,y+59,details,w-24,10,mut)
def footer(s):wrap(28,485,s,903,9,mut,leading=12)
start(1,'01 / TARGET & MODEL','3,000 base. 3,700 stretch.','Bengaluru campus-first festival  |  2 days  |  10-week execution  |  all future figures are assumptions')
metric(28,112,290,'2025 HISTORICAL EXTERNAL','2,050 attendees','2,800 registrations; 73.2% show-up; ₹274k spend; ₹133.66 CAC.')
metric(335,112,290,'BASE CASE · +46%','3,000 attendees','4,117 forecast registrations; ₹400k planned spend; ₹133.33 blended CAC.')
metric(642,112,290,'STRETCH · +80%','3,700 attendees','5,054 minimum registrations; ~₹495k historical-CAC benchmark; 300 seats left.')
rect(28,219,431,246,white,line);text(40,230,'Audience sizing · modeled identified prospects',13,ink,True);wrap(40,252,'Bengaluru: partner societies, technical colleges and student communities offer trackable peer distribution; prioritize high-intent, low-CAC cohorts.',401,10,mut)
for i,(name,b,s,why) in enumerate([('Partner campus students','3,100','3,800','Direct society links; trusted peer invites'),('Other students / young professionals','1,500','1,850','High-intent search, communities and creators'),('Alumni / local interest groups','706','894','Targeted referrals and retargeting')]):
 y=300+i*42; text(40,y,name,10,ink,True);text(337,y,b,10,blue,True);text(400,y,s,10,teal,True);text(40,y+14,why,9,mut)
text(40,282,'Segment',9,mut,True);text(337,282,'Base',9,mut,True);text(400,282,'Stretch',9,mut,True);text(40,433,'Total identified (after dedup): 5,306 / 6,544',11,ink,True)
rect(470,219,462,246,white,line);text(482,230,'Reach → external registrations → attendance',13,ink,True)
for j,(stage,h,b,s) in enumerate([('Reported exposures*','668,711','747,711','900,000'),('Identified external','3,625','5,306','6,544'),('External registrations','2,800','4,117','5,054'),('Unique external attendees','2,050','3,000','3,700')]):
 y=274+j*29;text(482,y,stage,10,ink);text(672,y,h,10,mut);text(763,y,b,10,blue,True);text(850,y,s,10,teal,True)
text(672,251,'History',9,mut,True);text(763,251,'Base',9,mut,True);text(850,251,'Stretch',9,mut,True)
wrap(482,398,'History: identified → reg 77.2%; reg → attend 73.2%. Base plan slightly exceeds 4,098 minimum regs; 4,000 unique capacity assumed, venue and peak occupancy must be confirmed.',438,10,mut)
footer('* Exposure counts are not unique reach. Audience sizes and stretch exposure are hypotheses, not city census estimates. Source: supplied Attendee Dataset (external IDs, admitted check-ins, marketing spend).');c.showPage()
start(2,'02 / PRIORITY & ALLOCATION','Five bets. Release spend against evidence.','ICE-lite = incremental attendees × confidence ÷ effort (judgmental inputs). ₹126k incremental + ₹274k baseline = ₹400k.')
headers=['Rank / strategy & rationale','ICE inputs → score','Spend / lift','Resources / timing','Pilot & leading KPI'];xs=[28,315,478,610,772];ws=[277,153,122,152,160];rect(28,112,904,29,ink,rad=5)
for x,h in zip(xs,headers):text(x+7,120,h,10,white,True)
rows=[('1  Ambassadors + referrals','Peer trust; history: referrals 275/350, ambassadors 390/520.','260 × .85 ÷ 2 = 110.5','₹23k / +260','Campus lead; 6 campuses; T-8 to T-3w','Randomize invite; tracked reg/ambassador; CAC ₹88'),('2  College partner days','Partner societies; historical 385/450 show-up.','240 × .85 ÷ 2 = 102','₹19k / +240','Partnerships lead; 12 societies; T-7 to T-2w','QR cohort vs comparison; show-up ≥80%'),('3  Search + landing page','High intent; organic 195/250 show-up.','185 × .80 ÷ 1.6 = 92.5','₹13k / +185','Growth analyst + web; T-6 to T-1w','A/B form; start→reg ≥65%'),('4  Micro-creators + QR','Niche creators; historical 175/350 show-up.','90 × .55 ÷ 2 = 24.8','₹30k / +90','Creator lead; 5 pilots; T-6 to T-3w','Matched creator/holdout; CAC ≤₹170 gate'),('5  Paid retargeting','Retarget engaged users; historical paid CAC ₹274.','175 × .45 ÷ 4 = 19.7','₹41k / +175','Performance lead; T-5 to T-1w','Audience split; incremental CAC ≤₹170')]
for i,row in enumerate(rows):
 y=145+i*61;rect(28,y,904,57,white if i%2==0 else '#EAF0F7',rad=4);text(35,y+6,row[0],11,ink,True);wrap(35,y+23,row[1],270,9,mut);wrap(322,y+9,row[2],147,11,ink,True);wrap(485,y+9,row[3],116,11,blue,True);wrap(617,y+6,row[4],144,10,ink);wrap(779,y+6,row[5],145,10,ink)
rect(28,453,904,27,'#E0F2EF',rad=5);text(38,460,'Commit P1–P3 first; gate P4/P5 (forecast CAC ₹333/₹234). Reallocate unspent pilot budget; never treat +950 as proven lift.',10,teal,True)
footer('Reject broad awareness/celebrity buys without measured lift. Net contribution assumes deduplication; validate shared audience, attribution and holdout. Stretch budget only after proven marginal efficiency.');c.showPage()
start(3,'03 / EXPERIMENTS & DECISIONS','Instrument first. Scale only on measured lift.','Weekly review; minimum 50 registrations before CAC stop/scale decisions; compare unique external IDs and verified attendance.')
xs=[28,208,426,655];ws=[174,212,223,277];rect(28,112,904,29,ink,rad=5)
for x,h in zip(xs,['Bet / key risk','Test / early signal','Scale / change threshold','Stop / corrective action']):text(x+7,120,h,10,white,True)
exp=[('P1 · Referral loops','Duplicate/referral fraud','Randomized invite; 25 regs/week; unique codes','Scale CAC ≤₹134, show-up ≥72%; change if duplicate rate >5%','Stop CAC >₹170 or no holdout lift; revoke repeated codes; shift to high-yield societies.'),('P2 · College partners','Low partner participation','Matched campuses; QR registrations per society','Scale show-up ≥80%, CAC ≤₹134; change if <25 regs/week','Stop CAC >₹170/no lift; replace inactive partner, send calendar reminders.'),('P3 · Search / landing','Form friction / low intent','A/B short form; start→reg conversion','Scale ≥65% start→reg, CAC ≤₹134; change at 45–65%','Stop CAC >₹170/no lift; repair page speed/form, remove low-intent queries.'),('P4 · Micro-creators','Vanity views / attribution','Matched creator groups; code-to-reg and verified scans','Scale CAC ≤₹134; change ₹134–170; pilot only until proof','Stop CAC >₹170/no lift; cap payout, replace creator; shift residual budget.'),('P5 · Paid retargeting','Fatigue / cannibalization','Random holdout; repeat exposure + incremental registration','Scale CAC ≤₹134, show-up ≥72%; change ₹134–170','Stop CAC >₹170/no lift; exclude converted users, refresh creatives, cap frequency.')]
for i,row in enumerate(exp):
 y=145+i*59;rect(28,y,904,55,white if i%2==0 else '#EAF0F7',rad=4);text(35,y+5,row[0],10,ink,True);wrap(35,y+21,row[1],160,9,mut);wrap(215,y+5,row[2],199,10,ink);wrap(433,y+5,row[3],210,10,ink);wrap(662,y+5,row[4],260,10,ink)
rect(28,447,904,34,'#E0F2EF',rad=5);wrap(38,452,'Growth Center: update actuals → inspect funnel/CAC vs forecast and thresholds → ask analyst for evidence and recommendation → confirm task with owner/deadline. Scale also requires budget compliance, >10% cap headroom and positive lift.',880,10,teal,True,12)
footer('Early leading indicators are provisional; final CAC requires verified check-ins. No causal experiment is supplied. Stretch near cap requires a revised safety/occupancy plan rather than bypassing the gate.');c.showPage();c.save()
