# artwork for the command module's main display console, one unit = 0.709 mm, 3000 x 1149
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import json,math,glob,random
random.seed(5);S=3;W,H=3000,1149
F=next(iter(glob.glob('/usr/share/fonts/truetype/google-fonts/ofl/barlowcondensed/*SemiBold.ttf')+glob.glob('/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf')))
G0,G1,WH=(104,107,107),(112,115,115),(238,238,232)
fc={}
def fnt(h,k=S):
    a=int(h*k*1.38); fc.setdefault(a,ImageFont.truetype(F,a)); return fc[a]
im=Image.new('RGB',(W*S,H*S),G0);d=ImageDraw.Draw(im);bp=Image.new('L',im.size,110);bd=ImageDraw.Draw(bp)
def plate(p,f=G1):
    q=[(x*S,y*S) for x,y in p];d.polygon(q,fill=f);d.line(q+[q[0],q[1]],fill=(150,152,150),width=int(1.4*S),joint='curve');d.line([(x+S*1.3,y+S*1.3) for x,y in q+[q[0],q[1]]],fill=(74,76,77),width=S,joint='curve');bd.polygon(q,fill=200)
def T(x,y,t,h=6.2,c=WH):
    t=t.replace('₂','2').replace('₀','0')
    for i,l in enumerate(t.split('/')): d.text((x*S,(y+i*8.6)*S),l.replace('|','/'),font=fnt(h),fill=c,anchor='mm')
def V(x,y,t):
    for i,c in enumerate(t): T(x,y+i*8.4,c,5.6)
def ln(p,w=1.1,c=WH): d.line([(x*S,y*S) for x,y in p],fill=c,width=max(1,int(w*S)),joint='curve')
def B(x0,x1,y,t,h=6.2):
    t=t.replace('₂','2');w=max(fnt(h).getlength(l) for l in t.replace('|','/').split('~'))/S/2+4;m=(x0+x1)/2;ln([(x0,y+6),(x0,y),(m-w,y)]);ln([(m+w,y),(x1,y),(x1,y+6)]);T(m,y,t,h)
L=lambda *p:[tuple(q) for q in p]
# raised label plates
plate(L((288,484),(326,484),(326,590),(424,595),(424,735),(680,745),(680,938),(824,955),(824,1130),(213,1130),(213,931),(36,929),(50,760),(170,600)))
plate(L((478,218),(812,218),(820,226),(820,470),(812,478),(478,478)))
plate(L((1141,134),(1283,152),(1283,191),(1500,191),(1700,191),(1838,181),(1840,206),(2128,208),(2128,778),(1800,788),(1160,788),(1160,650),(1170,560),(1141,470),(1158,400),(1158,262),(1141,260)))
plate(L((870,772),(1147,772),(1147,850),(1118,920),(1118,1000),(1000,1010),(960,1000),(960,1040),(935,1122),(872,1122)))
plate(L((1808,788),(2128,788),(2128,1042),(1998,1042),(1808,870)))
plate(L((2175,113),(2300,113),(2490,240),(2490,262),(2470,370),(2580,370),(2645,440),(2645,650),(2665,730),(2860,680),(2928,760),(2972,980),(2960,1090),(2930,1116),(2175,1116)))
plate(L((903,480),(1157,480),(1157,770),(903,770)),(120,123,122))
# ---- panel 1
P=json.load(open('pos.json'));cx=lambda p:((p[0]+1.0659)*1410.1,(.9982-p[1])*1490.2)
T(303,511,'CMC ATT/IMU');T(299,581,'GDC');B(222,375,603,'FDAI');T(238,613,'SCALE');T(274,613,'SELECT');T(358,613,'SOURCE');T(395,601,'ATT SET/IMU');T(395,664,'GDC')
T(305,621,'1|2',5.4);T(305,639,'2',5.4);T(305,658,'1',5.4);T(325,621,'CMC',5.4);T(323,635,'ATT/SET',5.4);T(325,658,'GDC',5.4);T(194,627,'ERR  RATE',5.2);T(194,635,'5  |  1/5  |  5',5.2);T(194,653,'50|15  50|10',5.2)
B(157,266,685,'MANUAL ATTITUDE');T(175,694,'ROLL');T(211,694,'PITCH');T(247,694,'YAW');T(284,685,'LIMIT/CYCLE');T(320,676,'ATT/DEADBAND/MAX');T(357,685,'RATE/HIGH');T(396,685,'TRANS CONTR/PWR');T(284,746,'OFF');T(320,746,'MIN');T(357,746,'LOW');T(393,746,'OFF');T(138,703,'ACCEL/CMD',5.2);T(141,719,'RATE/CMD',5.2);T(138,737,'MIN IMP',5.2)
B(84,278,768,'ROT CONTR PWR');B(84,171,777,'NORMAL');B(184,278,777,'DIRECT');T(127,787,'1 – AC|DC – 2');T(231,787,'1 – MNA|MNB – 2');V(73,805,'OFF');V(288,805,'OFF');T(127,841,'AC');T(202,841,'MNA');T(259,841,'MNB');T(337,777,'SC CONT/CMC');T(376,777,'CMC MODE/AUTO');T(338,839,'SCS');T(375,839,'FREE');V(403,803,'HOLD');T(460,768,'LV α | SPS Pc')
B(102,222,852,'BMAG MODE');T(120,861,'ROLL');T(162,861,'PITCH');T(204,861,'YAW');T(84,869,'RATE 2',5.2);T(84,883,'ATT 1/RATE 2',5.2);T(84,905,'RATE 1',5.2);T(268,857,'SPS THRUST/DIRECT ON');T(268,952,'NORMAL')
B(372,485,872,'ΔV THRUST');T(388,881,'A');T(429,881,'– NORMAL –');T(470,881,'B');T(429,943,'– OFF –');T(142,921,'ATTITUDE SET')
B(320,386,967,'SCS TVC');T(335,976,'PITCH');T(371,976,'YAW');B(393,559,967,'SPS GIMBAL MOTORS');T(415,976,'1');T(436,976,'PITCH');T(475,976,'2 – START – 1');T(527,976,'YAW   2');T(472,1028,'– OFF –');T(300,986,'AUTO',5.2);T(300,997,'RATE/CMD',5.2);T(299,1015,'ACCEL/CMD',5.2)
T(607,967,'ΔV CG/LM|CSM');B(626,700,960,'ELS');T(645,970,'LOGIC');T(682,970,'AUTO');T(718,960,'CM RCS/LOGIC');B(738,813,960,'CM PRPLNT');T(756,970,'DUMP');T(793,970,'PURGE');T(607,1032,'CSM');T(645,1032,'OFF');T(682,1032,'MAN');T(718,1032,'OFF');T(756,1032,'OFF');T(793,1032,'OFF')
T(259,1043,'IMU CAGE');B(282,351,1034,'ENTRY');T(298,1041,'EMS/ROLL');T(334,1050,'.05 G');B(355,425,1034,'LV|SPS IND');T(370,1050,'α');T(407,1050,'SII|SIVB');B(430,498,1041,'TVC GMBL DRIVE',5.4);T(443,1050,'PITCH');T(480,1050,'YAW');T(461,1050,'1');T(316,1101,'OFF');T(370,1101,'Pc');T(407,1101,'GPI');T(461,1101,'2');V(511,1066,'AUTO')
B(591,659,1041,'FCSM');T(606,1050,'SPS A');T(643,1050,'SPS B');T(624,1102,'RESET | OVERRIDE');B(664,810,1041,'EVENT TIMER');T(680,1050,'RESET');T(716,1050,'START');T(770,1050,'MIN – TENS – SEC');T(680,1102,'DOWN');T(716,1102,'STOP');T(770,1102,'UNITS')
B(530,683,750,'LV TANK PRESS');T(571,756,'S II FUEL ||S IVB OXID',5.2);T(637,759,'S – IVB FUEL',5.2);T(560,944,'PITCH');T(640,944,'YAW');B(546,652,953,'SPS GIMBAL')
T(540,226,'RNG SET',5.6);T(516,226,'V₀/SET',5.2);T(491,250,'ENTRY',5.2);T(490,270,'ΔV/TEST',5.2);T(494,292,'ΔV SET/VHF RNG',5.2);T(513,316,'ΔV',5.4);T(541,322,'OFF',5.4);T(566,317,'EMS/TEST',5.2);T(570,238,'5',5.2);T(583,252,'4',5.2);T(588,273,'3',5.2);T(582,295,'2',5.2);T(570,309,'1',5.2)
T(555,336,'NORMAL',5.6);T(563,351,'STBY  MODE',5.6);T(557,367,'BACKUP/VHF RNG',5.6);B(613,740,469,'ΔV|RANGE');T(786,239,'GTA');T(789,347,'ΔV | EMS SET/INCR',5.4);T(789,444,'DECR');T(637,172,'1',17)
# ---- panel 2
T(850+320,160,'A');T(1171,183,'B');T(1222,153,'SUIT/CAB ΔP',5.4);T(1261,158,'O₂ FLOW',5.4);B(1168,1280,207,'DOCKING PROBE');T(1187,216,'EXTD|REL');B(1208,1284,215,'RETRACT');T(1224,224,'PRIM');T(1261,224,'SEC');B(1286,1370,215,'EXTERIOR LIGHTS');T(1297,224,'RUN|EVA');T(1345,224,'RNDZ');T(1391,215,'TUNNEL/LIGHTS');T(1444,215,'LM PWR/CSM');T(1156,247,'OFF');T(1477,247,'OFF');T(1188,279,'RETRACT');T(1246,279,'2');T(1297,279,'OFF');T(1345,279,'SPOT');T(1391,279,'OFF');T(1444,279,'RESET')
B(1164,1314,293,'SM RCS');T(1177,300,'TEMP/PKG');T(1240,301,'PRESS/He SEC FUEL');T(1311,301,'PRPLNT QTY/He TK TEMP',5.4);B(1342,1472,292,'SM RCS');T(1408,301,'HELIUM 1')
for y in(340,):
    for i,c in enumerate('ABCD'): T(1353+i*36.3,y,c)
T(1408,351,'OPEN');T(1408,400,'CLOSE');T(1408,434,'HELIUM 2')
for i,c in enumerate('ABCD'): T(1353+i*36.3,478,c)
T(1408,484,'OPEN');T(1408,533,'CLOSE');T(1176,446,'He/TEMP');T(1240,445,'He MANF/PRESS');B(1206,1277,462,'CM RCS')
B(1187,1262,469,'UPTLM');T(1206,477,'CM');T(1243,477,'IU');T(1225,484,'ACCEPT');T(1280,469,'CM RCS/PRESS');T(1318,476,'SM RCS IND/He TK TEMP',5.4);T(1225,535,'BLOCK');T(1320,535,'PRPLNT QTY');T(1408,546,'PRIM PRPLNT')
B(1189,1327,577,'SM RCS HEATERS')
for i,c in enumerate('ABCD'): T(1208+i*36.5,586,c);T(1353+i*36.3,590,c);T(1353+i*36.3,701,c);T(1353+i*36.3,753,c)
T(1226,594,'PRIM');T(1299,594,'PRIM');T(1408,594,'OPEN');T(1408,643,'CLOSE');T(1226,643,'SEC');T(1299,643,'SEC');V(1180,611,'OFF');B(1260,1334,658,'CM RCS PRPLNT',5.4);T(1413,658,'SEC PRPLNT');B(1189,1254,687,'RCS');T(1208,695,'CMD/ON');T(1245,695,'TRNFR/CM');T(1280,702,'1');T(1317,702,'2');T(1408,704,'OPEN');T(1208,753,'OFF');T(1245,753,'SM');T(1299,753,'OFF');T(1408,759,'CLOSE');B(1335,1481,767,'SEC PRPLNT FUEL PRESS',5.6);T(1408,776,'SM RCS')
T(933,780,'EDS/AUTO');B(951,1022,780,'CSM|LM');T(969,788,'I-FINAL');T(1009,788,'SEP-2');B(1027,1096,780,'CM|SM SEP');T(1043,788,'1');T(1080,788,'2');T(1117,780,'SIVB|LM/SEP');T(932,846,'OFF')
B(876,1095,857,'ABORT SYSTEM');T(894,866,'PRPLNT/DUMP AUTO',5.6);T(936,866,'2 ENG OUT/AUTO',5.6);T(987,864,'LV RATES/AUTO',5.6);T(1058,865,'1 – TWR JETT – 2');T(895,925,'RCS CMD');T(936,925,'OFF');T(987,925,'OFF');T(1058,934,'AUTO');V(1108,890,'OFF')
B(880,996,944,'LAUNCH VEHICLE');T(897,952,'GUIDANCE/IU',5.6);T(936,952,'S II|S IVB/LV STAGE',5.4);T(977,959,'XLUNAR/INJECT',5.6);T(896,1022,'CMC');T(936,1022,'OFF');T(977,1022,'SAFE');T(900,1037,'MAIN RELEASE')
o=1500
B(1532,1795,226,'MISSION TIMER');T(1573,241,'HOURS');T(1624,241,'MIN');T(1663,241,'SEC');T(1720,232,'HOURS');T(1756,232,'MIN/– TENS –');T(1792,232,'SEC');T(1756,289,'– UNITS –');B(1614,1772,318,'CAUTION|WARNING');T(1632,326,'NORMAL');T(1672,326,'CSM');T(1713,326,'POWER');T(1733,326,'1');T(1755,326,'LAMP TEST',5.4);T(1787,309,'MSN/TIMER/START',5.4);T(1594,350,'BOOST');T(1632,375,'ACK');T(1672,375,'CM');T(1734,375,'2');T(1786,375,'RESET')
T(1546,357,'RCS INDICATORS');T(1546,476,'ECS INDICATORS');T(1524,484,'PRIM');T(1566,484,'SEC')
for a,t in((-90,''),(-62,'2'),(-26,'A'),(8,'B'),(35,'C'),(66,'D')): T(1546+46*math.sin(math.radians(a)),411-46*math.cos(math.radians(a)),t)
B(1608,1700,393,'CABIN FAN');T(1629,401,'1');T(1674,401,'2');B(1707,1776,393,'H₂ HEATERS',5.6);T(1743,401,'1  AUTO  2',5.6);B(1780,1858,393,'O₂ HEATERS',5.6);T(1818,401,'1  AUTO  2',5.6);T(1878,393,'O₂ PRESS IND/TANK 1',5.4);B(1908,1994,393,'H₂ FANS');T(1950,401,'1   AUTO   2');B(2010,2108,393,'O₂ FANS');T(2060,401,'1   AUTO   2');T(1654,451,'OFF');T(1780,451,'– ON –');T(1880,451,'SURGE TANK');T(2010,451,'– ON –')
B(1828,2118,235,'CRYOGENIC TANKS');T(1899,243,'PRESSURE');T(2044,243,'QUANTITY')
for x,t in((1862,'1  H₂  2'),(1935,'1  O₂  2'),(2010,'1  H₂  2'),(2082,'1  O₂  2')): T(x,253,t,5.6)
B(1624,1765,469,'ECS RADIATOR TEMP');T(1654,478,'PRIM | SEC');T(1700,478,'PRIM');T(1734,478,'SEC');B(1770,1910,469,'GLY EVAP PRIM | SEC-GLY DISCH',5);T(1798,478,'TEMP');T(1852,478,'STEAM PRESS',5.4);T(1895,478,'PRESS',5.4);B(1920,1985,478,'TEMP');T(1931,487,'SUIT');T(1967,487,'CABIN');B(2004,2066,478,'PRESS');T(2017,487,'SUIT');T(2051,487,'CABIN');T(2097,478,'PART PRESS/CO₂',5.4)
B(1530,1712,582,'ECS RADIATORS');B(1540,1610,604,'FLOW CONT');T(1532,612,'AUTO');T(1574,612,'PWR');T(1624,604,'MAN SEL/RAD 1');B(1648,1706,604,'HEATER');T(1659,612,'PRIM 1');T(1694,612,'SEC');T(1532,669,'2');T(1574,669,'MAN SEL/MODE');T(1615,669,'RAD 2');T(1658,669,'PRIM 2');T(1695,669,'OFF');T(1768,580,'SUIT COMPR ΔP');T(1858,580,'ACCUM PRIM | SEC H₂O',5.4)
T(1523,687,'POT H₂O HTR/MNA',5.4);B(1548,1608,687,'SUIT CIRCUIT',5.2);T(1579,695,'H₂O ACCUM',5.2);T(1560,704,'AUTO  1',5.2);T(1597,704,'ON',5.4);T(1633,695,'HEAT EXCH/ON',5.4);B(1650,1728,687,'SEC COOLANT LOOP',5.2);T(1670,704,'EVAP');T(1711,695,'PUMP/AC 1');T(1752,687,'H₂O/QTY IND/POT',5.4);B(1775,1928,687,'GLYCOL EVAP');T(1789,695,'TEMP IN/AUTO',5.4);T(1852,695,'STEAM PRESS',5.4);T(1831,704,'AUTO');T(1872,704,'INCR');T(1909,695,'H₂O FLOW/AUTO',5.4);T(1998,687,'CABIN TEMP');T(1952,704,'AUTO');T(2070,692,'AUTO');T(2103,726,'INCR')
for x,t in((1523,'MNB'),(1560,'AUTO 2'),(1597,'ON'),(1633,'BYPASS'),(1670,'RESET'),(1711,'AC 2'),(1752,'WASTE'),(1789,'MAN'),(1831,'MAN'),(1872,'DECR'),(1909,'ON'),(1952,'MAN')): T(x,753,t)
B(1820,2110,764,'HIGH GAIN ANTENNA');T(1860,772,'TRACK/AUTO');T(1897,772,'BEAM/WIDE');T(1955,772,'PITCH');T(2020,772,'S BAND ANT');T(2084,772,'YAW');T(1824,810,'MAN');V(1922,802,'MED');T(1860,838,'REACQ');T(1897,838,'NARROW');T(1955,848,'PITCH +90° POSITION',5.4);T(2065,848,'YAW  0°  POSITION',5.4);T(1955,943,'–90°');T(2065,943,'180°');T(2114,896,'90°');T(2015,900,'270°');T(2002,896,'0°',5.2)
B(2003,2076,950,'HIGH GAIN ANT');T(2062,958,'SERVO ELEC/PRIM',5.4);T(2026,966,'POWER');T(1992,989,'STBY');T(2026,1014,'OFF');T(2062,1014,'SEC');T(1851,83,'2',17);T(1763,52,'POST LDG VENT/VALVE UNLOCK',5.6);T(1762,209,'PULL')
# ---- panel 3
T(2228,132,'VHF ANTENNA');T(2229,147,'LEFT');T(2263,148,'SM');T(2188,167,'RECY');T(2275,168,'RIGHT');B(2180,2316,239,'SPS PRPLNT TANK');T(2191,247,'TEMP');B(2222,2308,247,'PRESS');T(2230,256,'He');T(2264,256,'FUEL');T(2306,256,'OXID');B(2326,2472,239,'FUEL CELL');T(2367,247,'FLOW');T(2438,247,'MODULE TEMP',5.6);T(2338,256,'H₂');T(2381,256,'O₂');T(2410,256,'SKIN');T(2452,256,'COND EXH',5.4);T(2226,389,'N₂');T(2523,279,'3',17)
B(2192,2346,419,'SPS ENGINE INJECTOR VALVES',5.6);T(2268,429,'1     A     2          3     B     4');T(2268,486,'← CLOSE      OPEN →');T(2272,508,'SPS QUANTITY');T(2301,535,'% OXID');T(2301,559,'% FUEL');T(2238,574,'OXID/UNBAL');T(2307,588,'TEST');T(2280,596,'1');T(2280,628,'2');B(2220,2290,654,'OXID FLOW VALVE',5.4);T(2244,663,'INCR');T(2281,663,'PRIM');T(2317,654,'PUG MODE/PRIM',5.6);T(2244,709,'DECR');T(2281,709,'SEC');T(2317,709,'AUX');T(2211,686,'NORM')
T(2394,397,'pH HI');T(2541,386,'FC RAD/TEMP/LOW');B(2385,2480,444,'FUEL CELL RADIATORS',5.6);T(2430,501,'– NORMAL –');T(2430,549,'– EMER BYPASS –');B(2384,2482,566,'FUEL CELL HEATERS',5.6);T(2430,624,'– OFF –');B(2502,2578,618,'FUEL CELL',5.6);T(2540,627,'MAIN BUS A');T(2596,503,'FUEL CELL/INDICATOR');T(2596,517+4,'',5);T(2430,656,'FUEL CELL PURGE')
for i in range(3):
    x=2394+i*36.5
    for y in(486,574,666): T(x,y,str(i+1))
    T(2506+i*36,670+8,str(i+1))
T(2430,678,'– H₂ –');T(2430,729,'– O₂ –');T(2542,729,'– OFF –');T(2625,678,'RESET');T(2625,729,'OFF');B(2384,2476,741,'FUEL CELL REACTANTS',5.6);T(2540,741,'MAIN BUS B');V(2364,694,'OFF')
B(2695,2768,744,'SPS He VLV'.replace('SPS ','SPS ')) if 0 else None
T(2225,744,'SPS He VLV');B(2252,2350,778,'SPS');T(2224,795,'1   AUTO   2');T(2278,787,'LINE HTRS/A|B',5.6);T(2310,816,'N₂/A',5.4);T(2338,787,'PRESS IND/He',5.6);T(2224,843,'ON');T(2278,843,'A');T(2342,843,'N₂ B');V(2180,811,'OFF')
for i,x in enumerate((2380,2417,2453,2489,2536,2585)): T(x,796,str(i%3+1))
T(2631,796,'RESET');T(2417,843,'– OFF –');T(2538,843,'– OFF –');T(2631,843,'OFF')
B(2190,2420,858,'S BAND NORMAL');T(2205,867,'XPNDR/PRIM');B(2228,2292,867,'PWR AMPL',5.6);T(2241,876,'PRIM');T(2278,876,'HIGH');B(2316,2412,867,'MODE');T(2327,876,'VOICE');T(2364,876,'PCM');T(2400,876,'RANGING');B(2430,2502,858,'S BAND AUX');T(2445,876,'TAPE');T(2482,876,'TV');B(2520,2596,858,'UP TLM');T(2533,876,'DATA');T(2579,867,'CMD/RESET');V(2606,886,'NORM');V(2181,890,'OFF')
for x,t in((2205,'SEC'),(2241,'SEC'),(2278,'LOW'),(2327,'RELAY'),(2364,'KEY'),(2400,'OFF'),(2445,'DN VOICE BU'),(2482,'SCI'),(2533,'UP VOICE BU'),(2579,'OFF')): T(x,923,t,5.6)
T(2644,872,'PWR AMPL');T(2645,912,'TAPE MOTION',5.6);B(2690,2822,859,'AC INVERTER');T(2703,867,'1/MN A');T(2756,867,'2/MN B');T(2809,867,'3/MN A');T(2703,923,'OFF');T(2756,923,'OFF');T(2809,923,'MN B');T(2840,898,'OFF')
B(2186,2262,947,'S BAND ANTENNA',5.4);T(2205,955,'OMNI/A');T(2241,963,'OMNI');T(2180,987,'B');T(2268,987,'D');T(2205,1011,'C');T(2241,1011,'HI GAIN');T(2323,951,'SQUELCH   A');B(2380,2520,943,'VHF AM');T(2411,952,'A');T(2454,952,'B');T(2433,961,'DUPLEX');T(2433,1010,'SIMPLEX');T(2497,952,'RCV ONLY/B DATA',5.4);T(2534,952,'VHF BCN/ON',5.4);T(2571,952,'VHF/RANGING',5.4);T(2497,1010,'A');T(2534,1016,'OFF');T(2571,1016,'OFF')
T(2738,951,'AC BUS 1');T(2738,1034,'AC BUS 2')
for y in(961,1044):
    for i in range(3): T(2703+i*36.5,y,str(i+1))
    T(2814,y,'RESET');T(2738,y+49,'– OFF –');T(2814,y+49,'OFF')
T(2205,1028,'FC REACS/VALVES/NORM',5.4);T(2241,1036,'H₂ PURGE/LINE HTR',5.4);T(2205,1093,'LATCH');T(2241,1093,'OFF');T(2323,1034,'SQUELCH   B');B(2400,2500,1036,'TAPE RECORDER',5.6);T(2411,1045,'PCM|ANLG',5.2);T(2448,1045,'RECORD',5.4);T(2484,1045,'FWD');B(2508,2570,1027,'POWER',5.6);T(2521,1036,'SCE/NORM');T(2557,1036,'PMP/NORM');T(2592,1027,'PCM/BIT RATE/HIGH',5.4);T(2411,1093,'LM PCM');T(2448,1093,'PLAY');T(2484,1093,'REWIND');T(2521,1093,'AUX');T(2557,1093,'AUX');T(2592,1093,'LOW')
T(2726,737,'DC INDICATORS');T(2856,737,'BATTERY CHARGE');T(2904,996,'AC INDICATOR')
for x,y,t in((2692,755,'MAIN BUS'),(2752,745,'BAT BUS'),(2780,764,'BAT/CHARGER'),(2780,794,'BAT C'),(2768,827,'PYRO BAT'),(2677,824,'FUEL CELL'),(2800+13,771,'OFF'),(2840,755,'A'),(2857,748,'B'),(2878,754,'C'),(2858,1022,'BUS 1/ØB'),(2948,1022,'BUS 2/ØB'),(2850,1048,'ØA'),(2951,1048,'ØC'),(2889,1011,'ØC'),(2918,1011,'ØA')): T(x,y,t,5.4)
# black and yellow box
hz=Image.new('RGB',(56*S,100*S),(24,22,18));hd=ImageDraw.Draw(hz)
for i in range(-120,120,13): hd.polygon([(i*S,0),((i+6)*S,0),((i+106)*S,100*S),((i+100)*S,100*S)],fill=(214,150,30))
im.paste(hz,(301*S,864*S))
for x0,y0,x1,y1 in((481,1099,482,1100),): pass
im.save('tex/mdc.png');bp.filter(ImageFilter.GaussianBlur(S*.6)).save('tex/mdc_b.png')
# ---- faces and labels
K=6
def face(n,w,h,f,bg=(9,10,11)):
    a=Image.new('RGB',(int(w*K),int(h*K)),bg);f(ImageDraw.Draw(a),a);a.save(f'tex/{n}.png')
def lab(n,w,h,t,bg,fg,s=6.2):
    def f(q,a):
        l=t.split('/')
        for i,c in enumerate(l): q.text((w*K/2,h*K/2+(i-(len(l)-1)/2)*s*1.28*K),c.replace('|','/'),font=fnt(s,K),fill=fg,anchor='mm')
    face(n,w,h,f,bg)
def tape(n,lo,hi,st,wd=30):
    def f(q,a):
        w,h=a.size
        for x in range(w):  # rounded drum
            c=int(16*(1-abs(x/w-.5)*1.4));q.line((x,0,x,h),fill=(c+3,c+3,c+4))
        for x0,sg in((.06*w,1),(.94*w,-1)): q.rectangle((min(x0,x0+sg*.07*w),.05*h,max(x0,x0+sg*.07*w),.95*h),fill=(205,205,198))
        for i in range(41):
            y=(.06+.88*i/40)*h;m=i%8==0;q.line((w*.34,y,w*(.46 if m else .40),y),fill=WH,width=K//2);q.line((w*(.54 if m else .60),y,w*.66,y),fill=WH,width=K//2)
            if m: q.text((w*.22,y),str(int(hi-(hi-lo)*i/40)),font=fnt(5.4,K),fill=WH,anchor='mm')
        for x,k in((.13,.42),(.87,.47)): q.polygon([((x-.05)*w,(k-.018)*h),((x+.05)*w,k*h),((x-.05)*w,(k+.018)*h)],fill=(60,205,190))
    face(n,wd,112,f)
for i,(a,b) in enumerate(((0,50),(0,40),(0,400),(0,1050),(0,100),(0,150),(0,20),(0,500))): tape(f'tp{i}',a,b,1,64)
def xf(n,ti):   # four-sector meter
    def f(q,a):
        w,h=a.size;c=w/2;q.ellipse((0,0,w,h),fill=(12,12,13))
        for A in(45,135,225,315):
            q.pieslice((w*.14,h*.14,w*.86,h*.86),A-38+90-90,A+38-0,fill=(214,214,206)) if 0 else None
        for A in(0,180): q.pieslice((w*.16,h*.16,w*.84,h*.84),A-36,A+36,fill=(214,214,206))
        q.ellipse((w*.44,h*.44,w*.56,h*.56),fill=(12,12,13))
        for A in range(-30,31,10):
            for s in(0,180):
                t=math.radians(A+s);q.line((c+.24*w*math.cos(t),c+.24*w*math.sin(t),c+.33*w*math.cos(t),c+.33*w*math.sin(t)),fill=(10,10,10),width=K//2)
        t=math.radians(random.uniform(-25,25));q.line((c,c,c+.33*w*math.cos(t),c+.33*w*math.sin(t)),fill=(200,60,30),width=K//2);q.text((c,h*.13),ti,font=fnt(5.2,K),fill=WH,anchor='mm')
    face(n,74,74,f)
for i,t in enumerate(('SUIT  O₂','INLET OUTLET','OUTLET','GLY EVAP','LB/HR  PSI','QUANTITY','PITCH','TUNE','YAW')): xf(f'xf{i}',t)
def dial(n,labs,a0,a1,ti,red=False,frac=.5):
    def f(q,a):
        w,h=a.size;c=w/2;q.ellipse((0,0,w,h),fill=(12,12,13));q.arc((w*.24,h*.24,w*.76,h*.76),a0-90,a1-90,fill=(216,216,208),width=int(w*.1))
        for i,l in enumerate(labs):
            t=math.radians(a0+(a1-a0)*i/(len(labs)-1)-90);q.text((c+.40*w*math.cos(t),c+.40*w*math.sin(t)),l,font=fnt(6,K),fill=WH,anchor='mm');q.line((c+.3*w*math.cos(t),c+.3*w*math.sin(t),c+.34*w*math.cos(t),c+.34*w*math.sin(t)),fill=WH,width=K//2)
        t=math.radians(a0+(a1-a0)*frac-90);q.line((c-.05*w*math.cos(t),c-.05*w*math.sin(t),c+.27*w*math.cos(t),c+.27*w*math.sin(t)),fill=WH,width=K);q.text((c,h*.70),ti,font=fnt(5.4,K),fill=WH,anchor='mm')
    face(n,76,76,f)
dial('dcA',['0','20','40','60','80','100'],-110,110,'DC AMPS');dial('dcV',['20','25','30','35','40','45'],-120,120,'DC VOLTS',frac=.38);dial('acV',['90','100','110','120','130','140'],-120,120,'AC VOLTS',frac=.5)
cwl=[['BMAG 1/TEMP','BMAG 2/TEMP','','CO₂ PP HI'],['PITCH/GMBL 1','YAW/GMBL 1','',''],['PITCH/GMBL 2','YAW/GMBL 2','CRYO/PRESS','GLYCOL/TEMP LOW'],['CM RCS/1','CM RCS/2','',''],['SM RCS/A','SM RCS/B','SM RCS/C','SM RCS/D'],['','','','']]
cwr=[['SPS FLANGE/TEMP HI','FC 1','FC 2','FC 3'],['','INV 1/TEMP HI','INV 2/TEMP HI','INV 3/TEMP HI'],['SPS PRESS','','AC BUS 1','AC BUS 2'],['','FC BUS/DISCONNECT','AC BUS 1/OVERLOAD','AC BUS 2/OVERLOAD'],['CMC','CREW/ALERT','MN BUS A/UNDERVOLT','MN BUS B/UNDERVOLT'],['ISS','C|W','O₂/FLOW HI','SUIT/COMPRESSOR']]
def cw(n,L,lit):
    def f(q,a):
        for r in range(6):
            for c in range(4):
                x,y=(3+c*45.5)*K,(3+r*15.4)*K;q.rectangle((x,y,x+43*K,y+13.6*K),fill=(96,92,88));t=L[r][c].split('/')
                for i,l in enumerate(t): q.text((x+21.5*K,y+6.8*K+(i-(len(t)-1)/2)*5.6*K),l.replace('|','/'),font=fnt(4.4,K),fill=(24,22,22),anchor='mm')
    face(n,185,96,f,(28,29,30))
cw('cwl',cwl,0);cw('cwr',cwr,0)
def ann(q,a):
    for i,l in enumerate(['UPLINK/ACTY','TEMP','NO ATT','GIMBAL/LOCK','STBY','PROG','KEY REL','RESTART','OPR ERR','TRACKER']):
        x,y=(6+(i%2)*45)*K,(8+(i//2)*20.3)*K;q.rectangle((x,y,x+40*K,y+17*K),fill=(118,122,116))
        t=l.split('/')
        for j,k in enumerate(t): q.text((x+20*K,y+8.5*K+(j-(len(t)-1)/2)*7.4*K),k,font=fnt(5.8,K),fill=(26,26,26),anchor='mm')
face('ann',96,154,ann,(112,116,111))
for n,t in(('les','LES/MOTOR/FIRE'),('can','CANARD/DEPLOY'),('sep','CSM|LV/SEP'),('apx','APEX/COVER/JETT'),('drg','DROGUE/DEPLOY'),('mnd','MAIN/DEPLOY'),('dmp','CM RCS/He/DUMP'),('ull','DIRECT/ULLAGE'),('thr','THRUST/ON'),('gdc','GDC/ALIGN')): lab('b_'+n,30,30,t,(10,10,11),(226,226,220),5.6)
lab('b_ma',42,34,'MASTER/ALARM',(52,30,28),(22,16,15),7);lab('b_ab',46,22,'ABORT',(128,120,116),(18,18,18),11)
names=['VERB','NOUN','+','-','0','7','4','1','8','5','2','9','6','3','CLR','PRO','KEY REL','ENTR','RSET']
for i,k in enumerate(names): lab(f'k{i}',30,30,k.replace(' ','/').replace('-','–'),(9,14,14),(232,234,228),8.2 if len(k)>2 else 14)
def tw(q,a):
    w,h=a.size
    for y in range(h): c=int(214*max(.12,math.cos((y/h-.5)*2.7)));q.line((0,y,w,y),fill=(c,c,int(c*.96)))
    for i in(-1,0,1): q.text((w/2,h/2+i*h*.3),str(2+i),font=fnt(12,K),fill=(20,20,20),anchor='mm')
face('tw',18,46,tw)
def cnt(q,a): q.text((a.size[0]/2,a.size[1]/2),'3 5 0',font=fnt(9,K),fill=WH,anchor='mm')
face('cnt',34,14,cnt)
for r in range(5):   # breaker and side panels: rows of names
    w,h=900,74;a=Image.new('RGB',(w*3,h*3),(106,109,109));q=ImageDraw.Draw(a)
    nm='MN A|MN B|BAT C|AC 1|AC 2|FDAI|BMAG|GDC|SPS|RCS|ELS|EDS|PYRO|SEQ|FLOAT|HTR|UPR|LWR|CM|SM|INV|FC|SIG|COND'.split('|');random.shuffle(nm);q.line((18,24,w*3-18,24),fill=WH,width=3)
    for g in range(4): q.rectangle(((115+g*225-34)*3,6,(115+g*225+34)*3,42),fill=(106,109,109));q.text(((115+g*225)*3,24),random.choice(['STAB CONTR SYS','REACTION CONTR','GMBL MOTOR','SERVICE PROP SYS','ESS POWER','ELS']),font=fnt(6.4,3),fill=WH,anchor='mm')
    for i in range(18): q.text(((26+i*50)*3,22*3),nm[i],font=fnt(6.6,3),fill=WH,anchor='mm');q.text(((26+i*50)*3,70*3),random.choice('5 2 10 7½ 3 15'.split()),font=fnt(5.8,3),fill=WH,anchor='mm')
    a.save(f'tex/cb{r}.png')
im.resize((1500,574),Image.LANCZOS).save('/tmp/mdc.png');print('ok')
# navigation station, tunnel hatch
def navp(q,a):
    w,h=a.size;q.rectangle((8*K,8*K,w-8*K,h-8*K),outline=(150,152,150),width=K)
    for x,y,t,s in((120,22,'SCANNING TELESCOPE',7),(320,22,'SEXTANT',7),(120,150,'SHAFT',6),(320,150,'TRUNNION',6),(60,200,'OPTICS',6),(60,209,'ZERO',5.4),(60,250,'OFF',5.4),(130,200,'OPTICS MODE',6),(130,209,'CMC',5.4),(130,250,'MAN',5.4),(200,200,'SPEED',6),(200,209,'HI',5.4),(200,250,'LO',5.4),(270,200,'COUPLING',6),(270,209,'DIRECT',5.4),(270,250,'RSLV',5.4),(360,196,'MARK',7),(360,262,'MARK REJECT',6),(220,290,'GUIDANCE AND NAVIGATION',9)): q.text((x*K,y*K),t,font=fnt(s,K),fill=WH,anchor='mm')
face('nav',440,310,navp,(110,113,113))
def hatp(q,a):
    c=a.size[0]/2
    for i,t in enumerate(('TO OPEN: EQUALIZE PRESSURE','VERIFY GAGE READS ZERO','TURN HANDLE  TO UNLATCH')): q.text((c,(14+i*13)*K),t,font=fnt(7.5,K),fill=(30,30,30),anchor='mm')
face('hat',190,54,hatp,(196,190,160))
