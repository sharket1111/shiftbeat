#!/usr/bin/env python3
"""Build en.html (English) from index.html (Korean). With a 3rd argument, also writes one combined
file that switches language with the EN / 한국어 button (python3 build_en.py index.html en.html dist/index.html). Run after every change to index.html.
Fails if any Korean text is left untranslated or if a table entry no longer matches."""
import re, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
DST = sys.argv[2] if len(sys.argv) > 2 else 'en.html'
T = [
# ---- head / language ----
('<html lang="ko">', '<html lang="en">'),
('<button class="lang" id="langbtn" type="button" lang="en">EN</button>', '<button class="lang" id="langbtn" type="button" lang="ko">한국어</button>'),




('// 오토 플레이: 노트 시각이 되면 대신 눌러줌 (롱노트는 끝까지 누르고 있다가 뗌)', '// autoplay: presses each note on time for you (holds are held to the end)'),
('SHIFTBEAT: 브라우저에서 바로 하는 4키 리듬게임 프로토타입. D F J K 키나 화면 터치로 떨어지는 노트를 판정선에서 치고, 곡 중간에 레인 셔플, 메아리 노트, 레인 합체, 중력 반전 기믹이 나온다. 코발트 블루 바탕에 주황, 노랑, 하늘, 분홍 레인. 리듬게임, 노트 게임, 건반 게임.',
 'SHIFTBEAT: a 4-key rhythm game that runs in the browser. Hit falling notes at the judgment line with D F J K or by touch, while lane shuffles, echo notes, lane merges and gravity flips change the board mid-song. Cobalt blue background with orange, yellow, cyan and pink lanes. Rhythm game, note game.'),
# ---- CSS comments ----
('/* 애니메이션 */', '/* Animations */'),
('/* ===== 곡 선택 화면: 왼쪽 목록 / 오른쪽 설정 ===== */', '/* ===== Song select: list on the left, settings on the right ===== */'),
('/* ===== 꾸미기 팝업 ===== */', '/* ===== Customize popup ===== */'),
# ---- HTML ----
('aria-label="일시정지"', 'aria-label="Pause"'),
('<p class="sub">4키 리듬게임인데 판이 가만히 안 있음</p>', '<p class="sub">A 4-key rhythm game where the board won\'t sit still</p>'),

('aria-label="설정"', 'aria-label="Settings"'),





('<button data-v="0.5">절반</button><button data-v="1">자동</button><button data-v="2">두 배</button>', '<button data-v="0.5">Half</button><button data-v="1">Auto</button><button data-v="2">Double</button>'),
('직접 고친 BPM 쓰는 중', 'Using your edited BPM'),

('롱노트: 꼬리 달린 노트는 끝까지 꾹 누르고 있어야 함. 누르는 동안 반 박마다 콤보가 올라감. 끄면 전부 한 번만 치는 노트로 바뀜', 'Hold notes: notes with a tail must be held to the end. Combo goes up every half beat while you hold. Off turns them all into single taps'),


('중력 반전: 판정선이 위로 올라가고 노트가 아래에서 위로 올라옴', 'Gravity flip: the judgment line moves to the top and notes rise from the bottom'),
('레인 합체: 클라이맥스에 4키가 2키로 합쳐짐. D나 F는 왼쪽, J나 K는 오른쪽', 'Lane merge: at the climax 4 keys merge into 2. D or F is left, J or K is right'),

('<b>롱노트 <i></i></b>', '<b>Hold notes <i></i></b>'),
('<b>레인 셔플 <i></i></b>', '<b>Lane shuffle <i></i></b>'),
('<b>메아리 <i></i></b>', '<b>Echo <i></i></b>'),
('<b>중력 반전 <i></i></b>', '<b>Gravity flip <i></i></b>'),
('<b>레인 합체 <i></i></b>', '<b>Lane merge <i></i></b>'),

('<span>셔플 종류</span>', '<span>Shuffle types</span>'),
('짝 바꾸기: D↔F, J↔K처럼 옆 레인 노트끼리 자리 바꿈">짝 바꾸기', 'Pair swap: notes in neighboring lanes swap, like D↔F and J↔K">Pair swap'),
('좌우 반전: D 노트가 K로, F 노트가 J로 내려오는 식으로 좌우가 뒤집힘">좌우 반전', 'Mirror: notes flip left to right, so D notes come down on K and F notes on J">Mirror'),
('양쪽 교체: 왼쪽 두 줄이랑 오른쪽 두 줄이 통째로 자리 바꿈">양쪽 교체', 'Side swap: the left two and right two lanes trade places">Side swap'),
('랜덤: 아무렇게나 섞임">랜덤', 'Random: any order">Random'),

('<p class="optlbl">노트 속도</p>', '<p class="optlbl">Note speed</p>'),
('<button data-v="slow">느림</button><button data-v="mid">보통</button><button data-v="fast">빠름</button>', '<button data-v="slow">Slow</button><button data-v="mid">Normal</button><button data-v="fast">Fast</button>'),


('🎨 꾸미기', '🎨 Customize'),
('<button class="big" id="go">시작</button>', '<button class="big" id="go">Start</button>'),


('aria-label="BPM 고치기 닫기"', 'aria-label="Close BPM editor"'),
('첫 줄 시작 = 마디 첫 박(쿵)이 나오는 시각(초). 곡 중간에 빨라지거나 느려지는 곳은 구간을 추가해. ▶ 누르면 그 구간을 딸깍 소리랑 같이 8초 들려줘서 맞는지 확인할 수 있음', 'First row start = the time (seconds) of the first downbeat of a bar. Add a section where the song speeds up or slows down. ▶ plays 8 seconds of that section with clicks so you can check it'),
('+ 구간 추가', '+ Add section'),
('자동으로 되돌리기', 'Back to auto'),
('이 박자로 채보 만들기', 'Make chart with this beat'),

('aria-label="꾸미기 닫기"', 'aria-label="Close customize"'),
('뒤에 보이는 화면에 바로 적용돼', 'Changes show up on the screen behind right away'),

('<span>노트 색</span>', '<span>Note colors</span>'),
('<button data-v="base">기본</button><button data-v="neon">네온</button><button data-v="pastel">파스텔</button><button data-v="mono">흰색</button>', '<button data-v="base">Default</button><button data-v="neon">Neon</button><button data-v="pastel">Pastel</button><button data-v="mono">White</button>'),
('<small>레인별 직접 고르기</small>', '<small>Pick per lane</small>'),
('aria-label="D 레인 색"', 'aria-label="D lane color"'),('aria-label="F 레인 색"', 'aria-label="F lane color"'),('aria-label="J 레인 색"', 'aria-label="J lane color"'),('aria-label="K 레인 색"', 'aria-label="K lane color"'),
('<span>노트 모양</span>', '<span>Note shape</span>'),
('<button data-v="bar">막대</button><button data-v="round">알약</button><button data-v="circle">동그라미</button><button data-v="diamond">다이아</button><button data-v="arrow">화살표</button><button data-v="photo">내 사진</button>', '<button data-v="bar">Bar</button><button data-v="round">Pill</button><button data-v="circle">Circle</button><button data-v="diamond">Diamond</button><button data-v="arrow">Arrow</button><button data-v="photo">My photo</button>'),
('<small id="npinfo">사진이 노트가 돼. 이 기기에만 저장</small>', '<small id="npinfo">Your photo becomes the note. Saved on this device only</small>'),
('노트 사진 고르기', 'Choose note photo'),
('<span>타격음</span>', '<span>Hit sound</span>'),
('<button data-v="chime">띵</button><button data-v="click">딸깍</button><button data-v="drum">퉁</button><button data-v="key1">타건음1</button><button data-v="key2">타건음2</button><button data-v="mine">내 소리</button><button data-v="off">음소거</button>', '<button data-v="chime">Chime</button><button data-v="click">Click</button><button data-v="drum">Drum</button><button data-v="key1">Key 1</button><button data-v="key2">Key 2</button><button data-v="mine">My sound</button><button data-v="off">Mute</button>'),
('<span>배경</span>', '<span>Background</span>'),
('<button data-v="base">기본</button><button data-v="color">색깔</button><button data-v="photo">사진</button>', '<button data-v="base">Default</button><button data-v="color">Color</button><button data-v="photo">Photo</button>'),
('<small>배경 색</small>', '<small>Background color</small>'),
('aria-label="배경 색"', 'aria-label="Background color"'),
('<small id="bgpinfo">사진은 이 기기에만 저장돼</small>', '<small id="bgpinfo">Photos are saved on this device only</small>'),
('>사진 고르기<', '>Choose photo<'),
('<label for="bgd">배경 어둡게 <b id="bgdv">40</b>%</label>', '<label for="bgd">Darken background <b id="bgdv">40</b>%</label>'),

('<button class="big" id="decodone">다 했어</button>', '<button class="big" id="decodone">Done</button>'),

('딸깍 소리에 맞춰서 화면 아무 데나 탭하거나 아무 키나 눌러. 처음 4번은 박자 익히기, 그다음 8번 치면 끝', 'Tap anywhere or press any key on each click. The first 4 are warm-up, then 8 more and you\'re done'),
('<div class="rank" id="cbig">준비</div>', '<div class="rank" id="cbig">Ready</div>'),

('<h1>일시정지</h1>', '<h1>Paused</h1>'),
('<button class="big" id="resume">계속하기</button>', '<button class="big" id="resume">Resume</button>'),
('<button class="ghost" id="restart">처음부터</button>', '<button class="ghost" id="restart">Restart</button>'),
('<button class="ghost" id="tomenu">메뉴로</button>', '<button class="ghost" id="tomenu">Menu</button>'),
('<p class="sub" style="margin:0">클리어!</p>', '<p class="sub" style="margin:0">Clear!</p>'),
('<button class="big" id="again">다시 하기</button>', '<button class="big" id="again">Play again</button>'),
('<button class="ghost" id="tomenu2">메뉴로</button>', '<button class="ghost" id="tomenu2">Menu</button>'),
# ---- chart data comments ----
('/* ===== 차트 데이터 (엔진이랑 분리) =====', '/* ===== Chart data (separate from the engine) ====='),
('bars: 마디마다 8칸(8분음표). 1~4 = D F J K, L = 왼쪽 합체 레인, R = 오른쪽, B = 양쪽 동시,', 'bars: 8 slots per bar (8th notes). 1-4 = D F J K, L = left merged lane, R = right, B = both,'),
('[14] 처럼 대괄호로 묶으면 동시 노트. 칸 수를 16개로 쓰면 16분음표가 됨.', 'brackets like [14] make a chord. Write 16 slots for 16th notes.'),
("노트 뒤에 - 를 붙이면 롱노트: '1---' 는 1번 레인을 3칸 동안 누르고 있기.", "A - after a note makes a hold: '1---' holds lane 1 for 3 slots."),
('노트 뒤에 ^ 를 붙이면 튕기는 노트: 치면 위로 튕겼다가 1박 뒤에 같은 레인으로 다시 떨어짐 (칸 안 먹음).', 'A ^ after a note makes a bounce note: it bounces up when hit and falls back to the same lane 1 beat later (takes no slot).'),
('events: bar(마디) / beat(박) 시점에 기믹 발동. 경고는 2박(=1초) 전부터 뜸. */', 'events: gimmicks fire at bar / beat. The warning shows 2 beats (1 second) before. */'),
("title:'SHIFTBEAT 데모'", "title:'SHIFTBEAT demo'"),
('// 0 카운트인', '// 0 count-in'),('// 1-4 인트로', '// 1-4 intro'),('// 12-19 셔플', '// 12-19 shuffle'),('// 20 원위치', '// 20 reset'),
('// 21-28 메아리', '// 21-28 echo'),('// 30-35 중력 반전', '// 30-35 gravity flip'),('// 37-44 합체', '// 37-44 merge'),('// 45 분리', '// 45 split'),
('// 46-53 원형 모드', '// 46-53 radial mode'),('// 54-57 아웃트로', '// 54-57 outro'),
("{bar:21,type:'echoOn',label:'메아리 노트',sub:'친 박자가 2박 뒤에 점선 노트로 돌아옴'}", "{bar:21,type:'echoOn',label:'Echo notes',sub:'Your hits come back 2 beats later as dotted notes'}"),
("{bar:30,type:'flip',label:'중력 반전!',sub:'노트가 아래에서 올라옴'}", "{bar:30,type:'flip',label:'Gravity flip!',sub:'Notes rise from the bottom'}"),
("{bar:36,type:'unflip',label:'중력 복구',sub:''}", "{bar:36,type:'unflip',label:'Gravity back',sub:''}"),
("{bar:37,type:'merge',label:'레인 합체!',sub:'D·F = 왼쪽, J·K = 오른쪽'}", "{bar:37,type:'merge',label:'Lane merge!',sub:'D·F = left, J·K = right'}"),
("{bar:45,type:'split',label:'레인 분리!',sub:'다시 4키'}", "{bar:45,type:'split',label:'Lanes split!',sub:'Back to 4 keys'}"),
("{bar:46,type:'radial',label:'원형 모드!',sub:'D← F↓ J↑ K→ 가운데 원으로 오는 노트를 막아'}", "{bar:46,type:'radial',label:'Radial mode!',sub:'D← F↓ J↑ K→ block notes flying into the circle'}"),
("{bar:54,type:'unradial',label:'레인 복귀',sub:''}", "{bar:54,type:'unradial',label:'Lanes back',sub:''}"),
# ---- engine ----
('/* ===== 엔진 ===== */', '/* ===== Engine ===== */'),
('// VIS: 화면 표시 지연(1프레임 정도) 보정', '// VIS: compensates display delay (about 1 frame)'),
('/* 기믹 옵션 + 셔플 종류 */', '/* Gimmick options + shuffle types */'),

("const SKL={pair:['짝 바꾸기 셔플!','옆 레인 노트끼리 자리 바꿈'],mirror:['좌우 반전!','노트 좌우가 거꾸로'],side:['양쪽 교체!','왼쪽 노트랑 오른쪽 노트가 바뀜'],random:['랜덤 셔플!','노트 레인이 랜덤으로 섞임']};",
 "const SKL={pair:['Pair swap!','Neighbor lane notes swap'],mirror:['Mirror!','Notes flip left to right'],side:['Side swap!','Left and right notes trade places'],random:['Random shuffle!','Note lanes are randomized']};"),
('// 같은 배치면 한 번 더 섞기', '// same layout as now: shuffle once more'),
("label:'원위치!',sub:'노트 배치 복귀'", "label:'Reset!',sub:'Notes back to normal'"),
('/* 레인 셔플: 판정선(키 위치)은 그대로 두고, 셔플 구간 노트가 내려오는 레인을 바꿈 */', '/* Lane shuffle: the judgment line (key positions) stays put; notes in shuffle sections come down in other lanes */'),
('/* ===== 템포 맵: 곡 중간에 BPM이 바뀌어도 박자 ↔ 시간을 맞게 바꿔줌 =====', '/* ===== Tempo map: converts beats <-> time even when the BPM changes mid-song ====='),
('구간마다 {t: 그 구간 첫 박 시각(초), spb: 1박 길이, b: 첫 박 번호} */', 'per section {t: time of its first beat (s), spb: seconds per beat, b: index of its first beat} */'),
('/* 데모 곡 난이도: 손으로 짠 채보(어려움)에서 빼거나 더해서 만듦 */', '/* Demo difficulties: made by removing from or adding to the hand-made chart (Hard) */'),
('// 동시치기 추가 (익스트림: 마디 첫 박, 마스터: 첫 박 + 셋째 박)', '// add chords (Extreme: first beat of each bar, Master: beats 1 and 3)'),
('// 빈 8분 자리 채우기 (익스트림은 두 마디에 한 번, 마스터는 전부 + 16분 꾸밈), 메아리 구간은 앞 2박만', '// fill empty 8th slots (Extreme every other bar, Master all + 16th pickups); echo sections only in the first 2 beats'),
('/* 두 손가락 채보 (쉬움·보통·어려움): 동시에 최대 2개, 롱노트 누르는 중엔 다른 손가락 하나만,', '/* Two-finger charts (Easy, Normal, Hard): at most 2 at once, only one other finger while holding,'),

('/* 레인 모양이 바뀐 직후 1마디: 롱노트 없음 + 1박에 노트 하나, 동시치기 없음, 튕기는 노트 없음 */', '/* One bar right after the lane layout changes: no holds, one note per beat, no chords, no bounce notes */'),
('// 롱노트 끄면 전부 단타로', '// holds off: all single taps'),
('/* ===== 내 노래 분석 → 자동 채보 =====', '/* ===== Analyze your song -> automatic chart ====='),
('1) 모노로 섞고 약 11kHz로 줄임  2) 짧은 FFT로 4대역 스펙트럴 플럭스(소리가 새로 튀는 정도) 계산', '1) mix to mono, downsample to about 11kHz  2) short FFTs give 4-band spectral flux (how much new sound pops up)'),
('3) 자기상관으로 BPM, 박 위치(위상), 마디 첫 박 추정  4) 박자 그리드 위에서 센 지점에만 노트', '3) autocorrelation estimates BPM, beat phase and the bar downbeat  4) notes only on strong points of the beat grid'),
('5) 마디별 에너지로 분위기 바뀌는 구간을 찾아 기믹 배치 */', '5) per-bar energy finds where the mood changes to place gimmicks */'),
("// 주변 평균을 빼서 '튀는' 부분만 남김", "// subtract the local average so only the 'pops' remain"),
('// BPM: 자기상관 (120 근처를 살짝 선호)', '// BPM: autocorrelation (slightly prefers around 120)'),
('// BPM을 ±0.8% 범위에서 세밀하게 다시 맞추면서 박 위치도 같이 찾음 (조금만 틀려도 곡 끝으로 갈수록 밀리니까)', '// refine BPM within ±0.8% while finding the beat phase (a tiny error drifts more toward the end of the song)'),
('/* 곡 중간 BPM 변화 찾기', '/* Find BPM changes inside a song'),
('1) 8초 창을 2초씩 옮기면서 그 구간 BPM을 자기상관으로 추정 (전체 BPM 근처 0.7~1.45배 범위)', '1) slide an 8 s window by 2 s and estimate its BPM by autocorrelation (0.7-1.45x the overall BPM)'),
('2) 비슷한 BPM끼리 묶고, 12초보다 짧은 묶음은 옆에 붙임', '2) group similar BPMs; groups shorter than 12 s join a neighbor'),
('3) 묶음마다 BPM·박 위치를 다시 맞추고, 원래 BPM보다 확실히 잘 맞을 때만 변화로 인정', '3) refit BPM and phase per group; count it as a change only if it fits clearly better than the overall BPM'),
('4) 바뀌는 순간은 앞뒤 박자가 제일 잘 맞는 지점으로 */', '4) the change point is where both the old and new beat fit best */'),
('// 1박 간격 + 2박·반 박 간격도 같이 잘 맞는 템포를 고름 (1.5박 같은 엉뚱한 답 방지)', '// pick a tempo that also fits at 2 beats and half a beat (avoids odd answers like 1.5 beats)'),
('// 2박마다 반복되는 패턴이면 반으로 잡힐 수 있어서, 두 배 빠른 템포도 거의 똑같이 맞으면 그쪽으로', '// patterns that repeat every 2 beats can read as half tempo, so prefer double tempo if it fits almost as well'),
('// 3개씩 중앙값으로 다듬기', '// smooth with a median of 3'),
('// 짧은 묶음(12초 미만)은 BPM이 가까운 이웃에 붙이기', '// short groups (under 12 s) join the neighbor with the closer BPM'),
('// 원래 BPM(전체)보다 확실히 잘 맞는 구간만 남기기', '// keep only sections that clearly fit better than the overall BPM'),
('// 바뀌는 지점: 앞 구간 박자 + 뒤 구간 박자가 가장 잘 맞는 시각', '// change point: the time where the previous and next section beats fit best'),
('/* 직접 고친 BPM: [{t: 구간 시작(초), bpm}] → 박자 지도. 첫 줄 시작은 마디 첫 박으로 봄 */', '/* Edited BPM: [{t: section start (s), bpm}] -> tempo map. The first row start is treated as a bar downbeat */'),

("SLBL=[['레인 셔플!','키 글자 위치를 따라가'],['또 셔플!','좌우 완전 반전'],['셔플!','왼쪽 오른쪽 통째로 교체'],['랜덤 셔플!','뇌정지 주의']]", "SLBL=[['Lane shuffle!','Follow the key letters'],['Shuffle again!','Fully mirrored'],['Shuffle!','Left and right swap'],['Random shuffle!','Brain freeze warning']]"),
("const GNAME={shuffle:'셔플',echo:'메아리',flip:'중력 반전',merge:'합체',radial:'원형 모드'};", "const GNAME={shuffle:'shuffle',echo:'echo',flip:'gravity flip',merge:'merge',radial:'radial'};"),
("const EVL={echoOn:['메아리 노트','친 박자가 2박 뒤에 점선 노트로 돌아옴'],echoOff:['',''],flip:['중력 반전!','노트가 아래에서 올라옴'],unflip:['중력 복구',''],merge:['레인 합체!','D·F = 왼쪽, J·K = 오른쪽'],split:['레인 분리!','다시 4키'],radial:['원형 모드!','D← F↓ J↑ K→ 가운데 원으로 오는 노트를 막아'],unradial:['레인 복귀','']};",
 "const EVL={echoOn:['Echo notes','Your hits come back 2 beats later as dotted notes'],echoOff:['',''],flip:['Gravity flip!','Notes rise from the bottom'],unflip:['Gravity back',''],merge:['Lane merge!','D·F = left, J·K = right'],split:['Lanes split!','Back to 4 keys'],radial:['Radial mode!','D← F↓ J↑ K→ block notes flying into the circle'],unradial:['Lanes back','']};"),
('/* 저장된 채보(노트 그대로) → 플레이용 채보. 기믹 켜기/끄기는 여기서 적용 */', '/* Saved chart (notes as stored) -> playable chart. Gimmick on/off is applied here */'),
('/* 난이도 숫자(Lv): 초당 칠 개수(평균·가장 빡센 5초), 동시치기, 롱노트, 기믹 수로 계산 */', '/* Difficulty number (Lv): hits per second (average and the densest 5 s), chords, holds and gimmick count */'),
('// 지역 평균 (1.5초)', '// local average (1.5 s)'),
('// 마디 단위 에너지 → 기믹 자리', '// per-bar energy -> gimmick spots'),
('// BPM 바뀌는 곳 알림', '// banner where the BPM changes'),
('// 기믹 전환 순간 앞뒤 비우기', '// clear notes around gimmick switches'),

('// 롱노트: 같은 손 쪽 다음 노트까지 여유가 있고 소리가 길게 이어지는 곳', '// holds: where the same hand has room before its next note and the sound sustains'),
('// 튕기는 노트: 같은 레인이 1.5박 비어 있고, 동시치기·롱노트·메아리 구간이 아닌 곳에서 드문드문', '// bounce notes: now and then, where the lane is empty for 1.5 beats, outside chords, holds and echo sections'),
('// 원형 모드: 화면 가운데 원, D는 왼쪽 F는 아래 J는 위 K는 오른쪽에서 날아옴', '// radial mode: a circle in the middle; D from the left, F from below, J from above, K from the right'),
('/* ===== 오디오 (곡을 직접 합성) ===== */', '/* ===== Audio (the song is synthesized) ===== */'),
('// 2박 딜레이 = 메아리', '// 2-beat delay = echo'),
('/* 지금 스피커에서 실제로 나오는 소리의 오디오 시각.', '/* Audio time of the sound actually coming out of the speaker right now.'),
("getOutputTimestamp로 '이 소리가 언제 실제로 나왔는지'를 받아서 화면 시계(performance.now)랑 맞춤.", "getOutputTimestamp tells when a sound was really played, matched against the screen clock (performance.now)."),
('(예전엔 outputLatency를 통째로 빼서, 폰에서는 노트가 늦게 오는 문제가 있었음) */', '(subtracting all of outputLatency used to make notes arrive late on phones) */'),
('/* 타격음: 합성 프리셋 3개 + 타건음 파일 2개 + 내가 올린 소리 + 음소거 */', '/* Hit sounds: 3 synthesized presets + 2 key sound files + your own sound + mute */'),
('/* ===== 판정 ===== */', '/* ===== Judgment ===== */'),
('/* 사진 노트: 사진에 레인 색을 살짝 입힌 버전 (투명한 부분은 그대로) */', '/* Photo notes: the photo lightly tinted with the lane color (transparent parts stay) */'),

('// 메아리: 메아리 구간에서 누른 건 (헛친 것까지) 2박 뒤에 같은 타이밍으로 돌아옴', '// echo: presses in an echo section (misses too) come back 2 beats later at the same timing'),
('// 롱노트 누르고 있는 동안 반 박마다 콤보 +1 (다른 리듬게임처럼)', '// +1 combo every half beat while holding (like other rhythm games)'),
('/* ===== 그리기 ===== */', '/* ===== Drawing ===== */'),
('// 레인 빛', '// lane glow'),('// 리셉터 + 키 글자', '// receptors + key letters'),('// 원형 모드: 가운데 원 + 4방향 방패', '// radial mode: center circle + 4 shields'),
('// 노트 (원형 모드에선 날아오는 방향으로 돌려서 그림)', '// notes (rotated toward their direction in radial mode)'),

('// 타격 이펙트: 링 + 파편', '// hit effect: ring + particles'),('// 롱노트 누르는 동안 반짝이', '// sparkles while holding'),('// 미스 했을 때 붉게 번쩍', '// red flash on a miss'),('// 시작 신호', '// start signal'),
('/* ===== 게임 흐름 ===== */', '/* ===== Game flow ===== */'),
("'아직 채보 만드는 중이야. 잠깐만!'", "'Still building the chart. One sec!'"),
("'  신기록!'", "'  New best!'"),

('/* ===== 입력 ===== */', '/* ===== Input ===== */'),('/* ===== 설정 ===== */', '/* ===== Settings ===== */'),

('/* 내 노래 불러오기 */', '/* Load your own song */'),
('`이 설정은 처음이라 채보 만드는 중 ${Math.round(p*100)}%`', '`First time with this setting, building chart ${Math.round(p*100)}%`'),
("st.textContent='채보 완성! 시작 누르면 이 곡으로 플레이함';", "st.textContent='Chart ready! Press Start to play this song';"),

('/* 분석이 끝난 곡은 나머지 난이도 채보도 뒤에서 만들어 둠 (Lv 숫자 보여주려고) */', '/* Once a song is analyzed, build the other difficulties in the background (to show their Lv) */'),
("c?my.name:'데모 비트'", "c?my.name:'Demo beat'"),
("lbl.textContent='분석 중...';st.textContent='파일 읽는 중';", "lbl.textContent='Analyzing...';st.textContent='Reading file';"),
("st.textContent='소리 풀어보는 중';", "st.textContent='Decoding audio';"),
('`박자 분석 중 ${Math.round(p*100)}%`', '`Analyzing beat ${Math.round(p*100)}%`'),
("st.textContent='분석 끝! 시작 누르면 이 곡으로 플레이함';", "st.textContent='Analysis done! Press Start to play this song';"),
("err&&err.message==='short'?'20초보다 긴 곡을 골라줘':'이 파일은 못 읽었어. mp3, m4a, wav나 mp4 영상으로 다시 해봐'", "err&&err.message==='short'?'Pick a song longer than 20 seconds':'Couldn\\'t read this file. Try mp3, m4a, wav or an mp4 video'"),
("lbl.textContent='+ 곡 추가';", "lbl.textContent='+ Add song';"),
('>+ 곡 추가<', '>+ Add song<'),
("$('anal').textContent='채보 새로 만드는 중'", "$('anal').textContent='Building a new chart'"),
("'새 채보 완성! 이 난이도 기록은 그대로 남아 있어'", "'New chart ready! Your records for this difficulty are kept'"),
('/* 최근 불러온 노래: 음악 파일 + 만든 채보를 이 기기(IndexedDB)에만 저장 */', '/* Recent songs: the music file + its charts saved on this device only (IndexedDB) */'),
("'저장 공간이 부족해서 이 노래는 최근 목록에 못 넣었어. 지금 플레이는 돼':'이 브라우저에선 최근 목록 저장이 안 돼. 지금 플레이는 돼'", "'Not enough storage to add this song to the list. You can still play it now':'This browser can\\'t save the recent list. You can still play it now'"),



("${r.pin?'고정 풀기':'고정하기'}", "${r.pin?'unpin':'pin'}"),
('${esc(r.name)} 목록에서 지우기', 'Remove ${esc(r.name)} from list'),


("st.textContent='저장된 노래 여는 중';", "st.textContent='Opening saved song';"),
("st.textContent='저장된 채보 그대로 불러왔어. 시작 누르면 플레이!';", "st.textContent='Loaded the saved chart as is. Press Start to play!';"),
("st.textContent='이 노래는 못 열었어. 목록에서 지우고 다시 불러와줘'", "st.textContent='Couldn\\'t open this song. Remove it from the list and load it again'"),
('/* 꾸미기 */', '/* Customize */'),
('/* 꾸미기 저장 슬롯 3개: 색, 모양, 타격음, 배경, 판정선 + 쓰던 사진까지 이 기기(IndexedDB)에 저장 */', '/* 3 customize save slots: colors, shape, hit sound, background, judgment line + photos in use, saved on this device (IndexedDB) */'),
("const SHN={bar:'막대',round:'알약',circle:'동그라미',diamond:'다이아',arrow:'화살표',photo:'사진 노트'},HSN={chime:'띵',click:'딸깍',drum:'퉁',key1:'타건음1',key2:'타건음2',mine:'내 소리',off:'음소거'},BGN={base:'기본 배경',color:'색 배경',photo:'사진 배경'};",
 "const SHN={bar:'Bar',round:'Pill',circle:'Circle',diamond:'Diamond',arrow:'Arrow',photo:'Photo note'},HSN={chime:'Chime',click:'Click',drum:'Drum',key1:'Key 1',key2:'Key 2',mine:'My sound',off:'Mute'},BGN={base:'Default bg',color:'Color bg',photo:'Photo bg'};"),
("'<em>비어 있음</em>'", "'<em>Empty</em>'"),
("'지금 꾸민 걸 저장해봐'", "'Save your current look'"),
('<b>슬롯 ${i}</b>', '<b>Slot ${i}</b>'),
("${s?'덮어쓰기':'저장'}</button><button data-load=\"${i}\"${s?'':' disabled'}>불러오기</button>", "${s?'Overwrite':'Save'}</button><button data-load=\"${i}\"${s?'':' disabled'}>Load</button>"),
('`슬롯 ${i}에 저장했어`', '`Saved to slot ${i}`'),
("'저장 공간이 부족해서 못 넣었어':'이 브라우저에선 슬롯 저장이 안 돼'", "'Not enough storage to save':'This browser can\\'t save slots'"),
('`슬롯 ${i} 불러왔어`', '`Loaded slot ${i}`'),
("$('npinfo').textContent='노트 사진 저장됨 (이 기기에만)'", "$('npinfo').textContent='Note photo saved (this device only)'"),
("$('npinfo').textContent='사진 저장은 못 했어. 이번에만 적용돼'", "$('npinfo').textContent='Couldn\\'t save the photo. It applies this time only'"),
("$('npinfo').textContent='이 사진은 못 읽었어'", "$('npinfo').textContent='Couldn\\'t read this photo'"),
("$('bgpinfo').textContent='사진 저장됨 (이 기기에만)'", "$('bgpinfo').textContent='Photo saved (this device only)'"),
("$('bgpinfo').textContent='사진이 커서 저장은 못 했어. 이번에만 적용돼'", "$('bgpinfo').textContent='The photo is too big to save. It applies this time only'"),
("$('bgpinfo').textContent='이 사진은 못 읽었어. 다른 사진으로 해봐'", "$('bgpinfo').textContent='Couldn\\'t read this photo. Try another one'"),
('/* 모디파이어 설명: 마우스는 올리면, 폰은 꾹 누르면(0.45초) 말풍선. 꾹 누른 뒤엔 켜기/끄기 안 바뀜 */', '/* Modifier tooltips: hover with a mouse, long-press (0.45 s) on a phone. A long-press does not toggle */'),



("$('cmsg').textContent='탭이 너무 적었어. 다시 해봐';$('cbig').textContent='실패';", "$('cmsg').textContent='Too few taps. Try again';$('cbig').textContent='Failed';"),

('/* BPM 직접 고치기 팝업 */', '/* Edit BPM popup */'),
("${i?'구간 '+(i+1)+' 시작(초)':'첫 박(초)'}", "${i?'Section '+(i+1)+' start (s)':'First beat (s)'}"),
('aria-label="구간 ${i+1} 들어보기"', 'aria-label="Listen to section ${i+1}"'),
('aria-label="구간 ${i+1} 지우기"', 'aria-label="Delete section ${i+1}"'),
('`${i+1}번 줄 BPM은 40~300 사이로 넣어줘`', '`Row ${i+1}: BPM must be between 40 and 300`'),
('`${i+1}번 줄 시작 시각이 곡 길이(${mm(dur)}) 밖이야`', '`Row ${i+1}: start time is outside the song length (${mm(dur)})`'),
('`${i+1}번 줄은 앞 구간보다 2초 이상 뒤여야 해`', '`Row ${i+1} must start at least 2 s after the previous section`'),
("my.man?'지금은 직접 고친 BPM이야':'자동으로 찾은 값이 들어가 있어'", "my.man?'Showing your edited BPM':'Showing the auto-detected values'"),
("man?'고친 BPM으로 채보 만드는 중':'자동 BPM으로 채보 만드는 중'", "man?'Building chart with your BPM':'Building chart with auto BPM'"),
("man?'고친 BPM으로 채보 완성! 저장도 됨':'자동 BPM으로 되돌렸어'", "man?'Chart ready with your BPM! Saved too':'Back to auto BPM'"),
('/* 꾸미기 팝업: 열면 메뉴를 숨겨서 뒤 화면(미리보기)에 바로 적용되는 걸 볼 수 있게 */', '/* Customize popup: hides the menu so you can see changes on the preview behind */'),
# ---- round 14: sections, video background, hit sound files ----
('// 마스터는 레인이 바뀌어도 노트를 줄이지 않음', '// Master keeps every note even when the lanes change'),
('const cb=inC(t)?.82:1; // 클라이맥스: 노트 조금 더', 'const cb=inC(t)?.82:1; // climax: a few more notes'),
('// 쉬는 구간: 박마다 하나까지만', '// rest section: at most one note per beat'),
('// 직접 찍은 클라이맥스 → 그 자리에 레인 합체 (없으면 제일 센 구간을 찾아서)', '// climax you marked -> lane merge there (otherwise the loudest section)'),
('<button class="mini wide" id="secedit">🎧 노래 들으면서 구간 찍기</button>', '<button class="mini wide" id="secedit">🎧 Mark sections while listening</button>'),
('>🎬 이 곡 배경 영상 넣기</label><button class="mini hide" id="vidoff">영상 빼기</button>', '>🎬 Add background video</label><button class="mini hide" id="vidoff">Remove video</button>'),

('aria-label="구간 찍기 닫기"', 'aria-label="Close section marking"'),
('노래 틀어놓고 원하는 순간에 버튼 누르면 그 시각이 찍혀. 클라이맥스는 레인 합체가 들어가고 노트가 조금 많아짐. 쉬는 구간은 노트가 확 줄어듦. BPM 바뀜은 그 시각부터 새 BPM. 셔플·메아리·중력 반전을 찍으면 그 종류는 자동 위치 대신 찍은 자리에 나와 (합체는 클라이맥스 자리)', 'Play the song and press a button at the moment you want. A climax gets a lane merge and a few more notes. A rest section gets far fewer notes. A BPM change uses the new BPM from that moment. Marking shuffle, echo or gravity flip puts that gimmick where you marked it instead of the automatic spot (the merge goes at the climax)'),
('aria-label="재생"', 'aria-label="Play"'),('aria-label="재생 위치"', 'aria-label="Playback position"'),
('<button id="mkclimax" data-k="climax">🔥 클라이맥스 시작</button><button id="mkrest" data-k="rest">😮‍💨 쉬는 구간 시작</button><button id="mkbpm" data-k="bpm">⏩ 여기서 BPM 바뀜</button><button id="mkshuffle" data-k="shuffle">🔀 셔플 시작</button><button id="mkecho" data-k="echo">🔁 메아리 시작</button><button id="mkflip" data-k="flip">🙃 중력 반전 시작</button>', '<button id="mkclimax" data-k="climax">🔥 Climax start</button><button id="mkrest" data-k="rest">😮‍💨 Rest start</button><button id="mkbpm" data-k="bpm">⏩ BPM changes here</button><button id="mkshuffle" data-k="shuffle">🔀 Shuffle start</button><button id="mkecho" data-k="echo">🔁 Echo start</button><button id="mkflip" data-k="flip">🙃 Gravity flip start</button>'),
('<button class="ghost" id="secclear">찍은 거 전부 지우기</button><button class="big" id="secok">이 구간으로 채보 만들기</button>', '<button class="ghost" id="secclear">Clear all marks</button><button class="big" id="secok">Make chart with these sections</button>'),
('<small id="hsinfo">짧은 소리 파일(1MB 이하)을 올리면 노트 칠 때 나와. 이 기기에만 저장</small>', '<small id="hsinfo">Upload a short sound file (under 1MB) to play when you hit a note. Saved on this device only</small>'),
('>효과음 파일 고르기<', '>Choose sound file<'),
("/* 곡별 배경 영상: 소리는 그대로 두고 영상만 배경에서 노래 시각에 맞춰 재생 */", "/* Per-song background video: the sound stays as is, the video plays in the background in time with the song */"),
("+(S.sec?` · 직접 찍은 구간 ${SECR.reduce((a,k)=>a+(S.sec[k]||[]).length,0)}개`:'')", "+(S.sec?` · ${SECR.reduce((a,k)=>a+(S.sec[k]||[]).length,0)} marked sections`:'')"),
('// 직접 찍은 셔플·메아리·중력 반전 → 그 종류는 찍은 자리에만 (안 찍은 종류는 자동)', '// marked shuffle / echo / gravity flip go only where you marked them (unmarked kinds stay automatic)'),
("$('vidlbl').textContent=has?'🎬 배경 영상 바꾸기':'🎬 이 곡 배경 영상 넣기';", "$('vidlbl').textContent=has?'🎬 Change background video':'🎬 Add background video';"),
("(my.vself?'영상 파일로 넣은 곡이라 영상이 배경에서 같이 나와':'배경 영상 있음. 소리는 원래 곡 그대로')", "(my.vself?'Added from a video file, so the video plays in the background':'Has a background video. The sound is the original song')"),
("$('anal').textContent='배경 영상 넣었어. 노래 시각에 맞춰서 재생돼';", "$('anal').textContent='Background video added. It plays in time with the song';"),
('// 앞쪽 무음은 건너뛰고 바로 소리 나게', '// skip leading silence so it sounds right away'),
("info.textContent='1MB보다 작은 소리 파일로 골라줘'", "info.textContent='Pick a sound file smaller than 1MB'"),
("info.textContent='효과음 저장됨 (이 기기에만)'", "info.textContent='Sound saved (this device only)'"),
("info.textContent='저장은 못 했어. 이번에만 적용돼'", "info.textContent='Couldn\\'t save it. It applies this time only'"),
("info.textContent='이 파일은 못 읽었어'", "info.textContent='Couldn\\'t read this file'"),
('/* 노래 들으면서 구간 찍기: 클라이맥스 / 쉬는 구간(시작~끝) / BPM 바뀌는 시각 */', '/* Mark sections while listening: climax / rest (start to end) / BPM change time */'),
("SECN={climax:'🔥 클라이맥스',rest:'😮‍💨 쉬는 구간',bpm:'⏩ BPM 바뀜',shuffle:'🔀 셔플',echo:'🔁 메아리',flip:'🙃 중력 반전'}", "SECN={climax:'🔥 Climax',rest:'😮‍💨 Rest',bpm:'⏩ BPM change',shuffle:'🔀 Shuffle',echo:'🔁 Echo',flip:'🙃 Gravity flip'}"),
("b.textContent=SECN[k]+(o?' 끝':' 시작')", "b.textContent=SECN[k]+(o?' end':' start')"),
('<label>시각(초)<input type="number" class="st"', '<label>Time (s)<input type="number" class="st"'),
('<label>새 BPM<input type="number" class="sbpm"', '<label>New BPM<input type="number" class="sbpm"'),
('aria-label="${i+1}번 줄 들어보기"', 'aria-label="Listen to row ${i+1}"'),
('aria-label="${i+1}번 줄 지우기"', 'aria-label="Delete row ${i+1}"'),
('<label>시작(초)<input type="number" class="sa"', '<label>Start (s)<input type="number" class="sa"'),
('<label>끝(초)<input type="number" class="sb"', '<label>End (s)<input type="number" class="sb"'),
('placeholder="끝 누르기"', 'placeholder="press end"'),
('m.textContent=`${fmt(t)}에 찍었어. 새 BPM 숫자를 넣어줘`', 'm.textContent=`Marked at ${fmt(t)}. Type the new BPM`'),
("m.textContent='시작하고 4초는 지나야 끝을 찍을 수 있어'", "m.textContent='Wait at least 4 seconds after the start before marking the end'"),
('m.textContent=`${SECN[k]} 시작 ${fmt(t)}. 끝나는 순간에 한 번 더 눌러`', 'm.textContent=`${SECN[k]} starts at ${fmt(t)}. Press again where it ends`'),
("'':'▶ 눌러서 노래 틀고 버튼으로 찍어봐'", "'':'Press ▶ to play the song, then mark with the buttons'"),
(',n=`${i+1}번 줄(${SECN[r.k]})`', ',n=`Row ${i+1} (${SECN[r.k]})`'),
('m.textContent=`${n} 시각이 곡 길이(${mm(D)}) 밖이야`', 'm.textContent=`${n}: the time is outside the song length (${mm(D)})`'),
('m.textContent=`${n} BPM은 40~300 사이로 넣어줘`', 'm.textContent=`${n}: BPM must be between 40 and 300`'),
('m.textContent=`${n} 끝을 아직 안 찍었어`', 'm.textContent=`${n}: the end isn\'t marked yet`'),
('m.textContent=`${n} 시작~끝은 곡 안에서 4초 이상이어야 해`', 'm.textContent=`${n}: start to end must be inside the song and at least 4 seconds`'),
("m.textContent='BPM 바뀌는 시각끼리는(첫 박 포함) 2초 이상 떨어져야 해'", "m.textContent='BPM change times (including the first beat) must be at least 2 seconds apart'"),
('man=bps.length?rows:null; // BPM 표시를 다 지우면 자동 BPM으로', 'man=bps.length?rows:null; // clearing every BPM mark goes back to auto BPM'),
("$('anal').textContent='찍은 구간으로 채보 만드는 중';", "$('anal').textContent='Building chart with your sections';"),
("$('anal').textContent='찍은 구간으로 채보 완성! 저장도 됨'", "$('anal').textContent='Chart ready with your sections! Saved too'"),
("$('secmsg').textContent='다 지웠어. 이대로 채보 만들면 자동으로 돌아감'", "$('secmsg').textContent='All cleared. Making the chart now goes back to auto'"),
('// 폰에서 영상 불러오기 시작시키기', '// nudge phones to start loading the video'),
('// mm: 합체 정도 (0 = 4레인, 1 = 2레인), pp: 레인 순서', '// mm: how merged (0 = 4 lanes, 1 = 2 lanes), pp: lane order'),
("// 노트는 '칠 때'의 레인 모양으로 내려옴: 합체 중이라도 분리된 뒤에 칠 노트는 4레인 자리·크기로,", "// notes fall in the lane layout of the moment you hit them: during a merge, notes hit after the split already look like 4-lane notes,"),
('// 레인 순서가 바뀌어도 내려오던 노트는 자리 그대로 (칠 때의 순서 기준)', '// and falling notes keep their place when the lane order changes (they use the order at hit time)'),
('// 칠 때의 최종 배치(애니메이션 중간값 말고)를 써서 노트가 레인 사이에 걸치지 않게', '// use the final layout at hit time (not a mid-animation value) so notes never sit between lanes'),

('<button class="kreset" id="kreset">기본값</button>', '<button class="kreset" id="kreset">Default</button>'),
('원형 모드: 레인이 다 사라지고 노트가 4방향에서 가운데 원으로 날아옴. 켜면 곡 전체를 원형 모드로 플레이. 난이도랑 상관없이 켜고 끌 수 있고, 켜면 셔플·합체·중력 반전은 안 나옴">⭕ 원형 모드 (곡 전체) <b id="radv">꺼짐</b>', 'Radial mode: the lanes vanish and notes fly from 4 directions into a center circle. On plays the whole song in radial mode, at any difficulty. Shuffle, merge and gravity flip are left out while it is on">⭕ Radial mode (whole song) <b id="radv">off</b>'),
("$('radv').textContent=RADIAL?'켜짐':'꺼짐';", "$('radv').textContent=RADIAL?'on':'off';"),
('// 이미 쓰는 키면 서로 자리 바꿈', '// a key that is already used swaps places'),



('// 원형 모드(곡 전체)가 켜져 있으면 레인 모양이 바뀌는 기믹(셔플·합체·중력 반전)은 빠짐', '// with radial mode (whole song) on, the lane-changing gimmicks (shuffle, merge, gravity flip) are left out'),
('// 원형 모드는 이제 곡 전체 토글', '// radial mode is now a whole-song toggle'),
('// 저장된 난이도·원형 모드로 미리보기 다시 만들기', '// rebuild the preview with the saved difficulty and radial mode'),

('<b>플릭 노트 <i></i></b>', '<b>Flick notes <i></i></b>'),
('손가락이 옮겨갈 시간 확보, 플릭 노트는 혼자 나오고 쓸어올리는 동안 같은 레인엔 노트 없게 */', 'enough time for a finger to move; flick notes come alone, with no note in the same lane while you swipe */'),
('// 플릭 노트 표시: 위쪽 겹꺾쇠 (치고 나서 그 방향으로 쓸어올림)', '// flick marker: double chevron (swipe that way after the hit)'),
("  setKeys(nk);$('keymsg').textContent=(kWait===4?'플릭 키':`${kWait+1}번 레인`)+` = ${kLabel(e.code)}`+(j>=0&&j!==kWait?` (원래 그 키 쓰던 레인이랑 바꿨어)`:'');", "  setKeys(nk);$('keymsg').textContent=(kWait===4?'Flick key':`Lane ${kWait+1}`)+` = ${kLabel(e.code)}`+(j>=0&&j!==kWait?` (swapped with the one that used that key)`:'');"),
("$('keymsg').textContent='D F J K, 플릭은 스페이스로 돌려놨어';", "$('keymsg').textContent='Back to D F J K, with Space for flick';"),
(" kWait=+b.dataset.i;$('keymsg').textContent=(kWait===4?'플릭 키로':`${kWait+1}번 레인에`)+` 쓸 키를 눌러 (Esc는 취소)`;", " kWait=+b.dataset.i;$('keymsg').textContent=`Press the key for `+(kWait===4?'flick':`lane ${kWait+1}`)+` (Esc cancels)`;"),



('💾 곡 파일로 저장 (친구한테 보내기)', '💾 Save as song file (send to a friend)'),
('<button data-i="4" class="kfl">플릭 ␣</button>', '<button data-i="4" class="kfl">Flick ␣</button>'),
('<h2 id="plh">👤 플레이어</h2>', '<h2 id="plh">👤 Players</h2>'),
('aria-label="플레이어 창 닫기"', 'aria-label="Close players"'),
('이 기기 안에서 이름별로 기록이 따로 저장돼. 서버 로그인은 아니라서 다른 기기랑은 안 이어지고, 비밀번호도 없음', 'Each name keeps its own records on this device. It is not a server login, so it does not carry over to other devices, and there is no password'),
('placeholder="새 플레이어 이름" aria-label="새 플레이어 이름"', 'placeholder="New player name" aria-label="New player name"'),
('<button class="mini" id="pladd">추가</button>', '<button class="mini" id="pladd">Add</button>'),

('aria-label="대결 창 닫기"', 'aria-label="Close battle"'),






('<p class="sub" style="margin:0" id="turnsub">대결</p>', '<p class="sub" style="margin:0" id="turnsub">Battle</p>'),
('<button class="big" id="turngo">시작</button>', '<button class="big" id="turngo">Start</button>'),



(' // 5번째 = 플릭 키', ' // 5th = flick key'),

('// 같은 곡·같은 시점이면 어느 기기에서든 똑같이 섞이도록 시각으로 시드', '// seeded by time so the same song shuffles the same way on every device'),
(' // 원래 레인: 위쪽에선 여기로 내려오다가 중간에 바뀐 레인으로 미끄러짐', ' // original lane: notes fall here up top, then slide into the shuffled lane midway'),
(' // 플릭은 한 레인 단타만', ' // flicks are single-lane taps only'),
("/* 플레이어(이 기기 안 로그인): 이름별로 기록 따로. 기본 플레이어 '나'는 원래 기록 그대로 씀 */", '/* Players (login on this device): records per name. The default player keeps the original records */'),
('/* 플릭 노트: 치고 나서 0.3초 안에 쓸어올려야(PC는 플릭 키) 판정이 확정됨. 플릭 키를 먼저 눌러뒀어도 됨 */', '/* Flick notes: the judgment locks in only after a swipe (flick key on PC) within 0.3 s of the hit. Pressing the flick key first also counts */'),
(' // 플릭 기다리는 중', ' // waiting for the flick'),
(' // 안 쓸어올리면 MISS', ' // no swipe = MISS'),
('// 셔플 구간 노트: 화면 위쪽에선 원래 레인으로 내려오다가 가운데쯤에서 섞인 레인으로 미끄러져 들어감', '// shuffle notes: fall in their original lane up top, then slide into the shuffled lane around the middle'),
('// 셔플 선: 이 선을 지나면서 노트가 섞인 레인으로 미끄러짐', '// shuffle line: notes slide into the shuffled lane as they cross it'),
('// 플릭 대기 중인 노트: 판정선에서 쓸어올릴 방향으로 겹꺾쇠가 올라감', '// flick pending: a double chevron rises from the judgment line in the swipe direction'),
('// 플릭: 친 손가락을 그대로 24px 이상 쓸면 확정', '// flick: swiping the same finger 24px or more locks it in'),
('/* ===== 플레이어 (이 기기 안 로그인) ===== */', '/* ===== Players (login on this device) ===== */'),
(' // 기본 플레이어 이름은 언어 따라 (나 / Me)', " // the default player's name follows the language"),
("// 곡 기록: '나'는 원래 자리(best), 다른 플레이어는 bp[플레이어]", '// song records: the default player uses best, others use bp[player]'),
('/* ===== 곡 파일 (.shiftbeat.zip): 음악 + 다섯 난이도 채보 + BPM·구간 설정을 한 파일로 ===== */', '/* ===== Song file (.shiftbeat.zip): music + charts for all five difficulties + BPM and section settings in one file ===== */'),
('// 폰은 공유창(카톡 등)으로, 안 되면 다운로드', '// phones use the share sheet, otherwise download'),


("return p?p.name||'나':'?'}", "return p?p.name||'Me':'?'}"),
("${p.id===PL.cur?'<small>지금 플레이 중</small>':''}", "${p.id===PL.cur?'<small>playing now</small>':''}"),
('aria-label="${escH(plName(p.id))} 지우기"', 'aria-label="Delete ${escH(plName(p.id))}"'),
("$('plmsg').textContent=`${nm} 지웠어`;", "$('plmsg').textContent=`Deleted ${nm}`;"),
("$('plmsg').textContent=`이제 ${plName()}(으)로 플레이해. 기록도 ${plName()} 걸로 저장됨`", "$('plmsg').textContent=`Now playing as ${plName()}. Records save under ${plName()}`"),
("$('plmsg').textContent='이름을 써줘'", "$('plmsg').textContent='Type a name'"),
("$('plmsg').textContent='이미 있는 이름이야'", "$('plmsg').textContent='That name is taken'"),
("$('plmsg').textContent='플레이어는 12명까지 만들 수 있어'", "$('plmsg').textContent='You can have up to 12 players'"),
("$('plmsg').textContent=`${nm} 만들었어. 지금부터 ${nm}(으)로 플레이`", "$('plmsg').textContent=`Added ${nm}. You are now playing as ${nm}`"),
('st.textContent=`곡 파일 준비 중 ${Math.round(p*100)}%`', 'st.textContent=`Preparing song file ${Math.round(p*100)}%`'),
("st.textContent='곡 파일 보냈어. 친구가 + 곡 추가로 넣으면 똑같은 노트로 플레이함'", "st.textContent='Song file sent. When your friend adds it with + Add song, they get the same notes'"),
('st.textContent=`${fn} 저장했어. 친구가 + 곡 추가로 이 파일을 넣으면 똑같은 노트로 플레이함. 다운로드가 안 되면 GitHub 페이지 버전에서 해봐`', "st.textContent=`Saved ${fn}. When your friend adds this file with + Add song, they get the same notes. If the download doesn't start, try the GitHub Pages version`"),
("st.textContent='곡 파일을 못 만들었어. 다시 해봐'", "st.textContent='Could not make the song file. Try again'"),
("st.textContent='곡 파일 읽는 중'", "st.textContent='Reading song file'"),
('st.textContent=`${r.name} 곡 파일 불러왔어. 보낸 사람이랑 똑같은 채보야`', 'st.textContent=`Loaded the song file for ${r.name}. Same chart as the sender`'),
("st.textContent='곡 파일(.shiftbeat.zip)을 못 읽었어. 다시 받아서 넣어줘'", "st.textContent='Could not read the song file (.shiftbeat.zip). Get it again and add it'"),

























("i<4?KEYS[i]:'플릭 '+kLabel(KB[4])", "i<4?KEYS[i]:'Flick '+kLabel(KB[4])"),
("$('keyhint').textContent=KEYS.join(' ')+' · 플릭 '+kLabel(KB[4])", "$('keyhint').textContent=KEYS.join(' ')+' · flick '+kLabel(KB[4])"),
('레인 셔플: 판정선이랑 키 위치는 그대로고, 곡 중간에 노트가 원래 레인으로 내려오다가 주황 점선을 지나면서 다른 레인으로 미끄러져 들어감. 노트 색이 도착할 레인 색이라 미리 알 수 있음. 섞이기 전에 배너로 알려줌. 아래에서 섞는 종류를 고를 수 있음', 'Lane shuffle: the judgment line and keys stay put. Midway through the song, notes fall in their original lane, then slide into another lane as they cross the orange dashed line. Each note already has the color of the lane it lands in. A banner warns you before it starts, and you can pick the shuffle types below'),

("st.textContent=err&&err.code==='declined'?'저장 안 했어':'여기선 파일 저장이 안 돼. GitHub 페이지 버전이나 컴퓨터 브라우저에서 해봐'", "st.textContent=err&&err.code==='declined'?'Not saved':'Saving files does not work here. Try the GitHub Pages version or a computer browser'"),
('// 압축 안 한 zip(저장 방식)으로 묶음: shiftbeat.json + 음악 파일', '// packed as an uncompressed (stored) zip: shiftbeat.json + the music file'),
('// 아티팩트 안에서는 플랫폼 저장 기능으로, 밖(GitHub 페이지)에서는 폰 공유창이나 다운로드로', '// inside the artifact viewer use its save feature; outside (GitHub Pages) use the share sheet or a download'),


('aria-label="랭킹 창 닫기"', 'aria-label="Close ranking"'),


('<button class="big" id="ollogin">구글로 로그인</button>', '<button class="big" id="ollogin">Sign in with Google</button>'),
('placeholder="랭킹에 보일 닉네임" aria-label="랭킹에 보일 닉네임"', 'placeholder="Nickname shown on the ranking" aria-label="Nickname shown on the ranking"'),
('<button class="mini" id="olsave">저장</button>', '<button class="mini" id="olsave">Save</button>'),
('<button class="mini wide" id="ollogout">로그아웃</button>', '<button class="mini wide" id="ollogout">Sign out</button>'),
('랭킹엔 구글 이름 말고 여기서 정한 닉네임만 보여', 'The ranking shows only the nickname you set here, not your Google name'),
('/* ===== 온라인 (파이어베이스): 구글 로그인 + 채보별 온라인 랭킹 =====\n   랭킹엔 구글 이름이 아니라 직접 정한 닉네임만 올라감. 외부 스크립트가 막힌 화면에선 안내만 띄움 */', '/* ===== Online (Firebase): Google sign-in + an online ranking per chart =====\n   Only the nickname you set goes on the ranking, never the Google name. Where outside scripts are blocked, it just shows a note */'),

("m.textContent='로그인 창 여는 중'", "m.textContent='Opening the sign-in window'"),
("m.textContent='로그인했어! 랭킹에 보일 닉네임을 정해줘'", "m.textContent='Signed in! Pick a nickname for the ranking'"),
("?'로그인 창을 닫았어':c==='auth/unauthorized-domain'?'이 주소는 파이어베이스 승인된 도메인에 없어서 로그인이 안 돼':!FBS?'온라인 기능을 못 불러왔어. GitHub 페이지 버전(sharket1111.github.io/shiftbeat)에서 해봐':'로그인 못 했어. 다시 해봐'", "?'You closed the sign-in window':c==='auth/unauthorized-domain'?'This address is not an authorized domain in Firebase, so sign-in does not work here':!FBS?'Could not load the online features. Try the GitHub Pages version (sharket1111.github.io/shiftbeat)':'Could not sign in. Try again'"),
("$('olmsg').textContent='로그아웃했어'", "$('olmsg').textContent='Signed out'"),
("$('olmsg').textContent='닉네임을 써줘'", "$('olmsg').textContent='Type a nickname'"),
("$('olmsg').textContent=`닉네임 ${v}(으)로 저장했어. 다음 기록부터 이 이름으로 올라감`", "$('olmsg').textContent=`Saved the nickname ${v}. Your next records go up under it`"),
("$('olmsg').textContent='닉네임을 서버에 못 올렸어. 다시 해봐'", "$('olmsg').textContent='Could not save the nickname online. Try again'"),
('// 채보 이름표: 곡 + 난이도 + 노트 지문 (모디파이어·BPM이 다르면 노트가 달라서 다른 랭킹)', '// chart id: song + difficulty + note fingerprint (other modifiers or BPM mean other notes, so another ranking)'),
("(mode==='custom'&&my?my.name:'데모 비트')", "(mode==='custom'&&my?my.name:'Demo beat')"),
('\'<p class="info">아직 기록이 없어. 첫 번째로 올려봐!</p>\'', '\'<p class="info">No records yet. Be the first!</p>\''),

("box.textContent='🏆 온라인 기록 올리는 중'", "box.textContent='🏆 Uploading to the online ranking'"),
('`<p class="olhead">🏆 온라인 랭킹 ${sc>os?(os<0?\'· 첫 기록 올렸어!\':\'· 내 최고 기록 갱신!\'):\'· 내 최고 기록은 그대로\'}${me>=0?` · 지금 ${me+1}등`:\'\'}</p>`', '`<p class="olhead">🏆 Online ranking ${sc>os?(os<0?\'· first record uploaded!\':\'· new personal best!\'):\'· your best stays the same\'}${me>=0?` · you are #${me+1}`:\'\'}</p>`'),
("box.textContent='🏆 온라인 기록을 못 올렸어. 인터넷이 되는지 확인해줘'", "box.textContent='🏆 Could not upload the record. Check your internet connection'"),
('\'<p class="info">아직 채보 만드는 중이야</p>\'', '\'<p class="info">Still building the chart</p>\''),
('\'<p class="info">랭킹 불러오는 중</p>\'', '\'<p class="info">Loading the ranking</p>\''),
('\'<p class="info">온라인 랭킹을 못 불러왔어. 인터넷이 되는지 확인하거나 GitHub 페이지 버전(sharket1111.github.io/shiftbeat)에서 열어봐</p>\'', '\'<p class="info">Could not load the online ranking. Check your internet connection or open the GitHub Pages version (sharket1111.github.io/shiftbeat)</p>\''),
(' // 전에 로그인했으면 세션 복구', ' // restore the session if signed in before'),
('<button class="acct" id="acbtn" type="button">🔑 로그인</button>', '<button class="acct" id="acbtn" type="button">🔑 Sign in</button>'),


('랭킹에 기록을 올리려면 첫 화면 오른쪽 위 🔑 로그인 버튼으로 구글 로그인해줘', 'To put your records on the ranking, sign in with Google using the 🔑 Sign in button at the top right of the home screen'),

('방장이 방을 만들고 코드를 알려주면 친구가 들어와. 방장이 시작을 누르면 다 같이 3초 뒤에 같은 노트로 시작하고, 치는 동안 서로 점수가 실시간으로 보여', "The host makes a room and shares the code so friends can join. When the host presses Start, everyone starts the same notes 3 seconds later and sees each other's scores live"),
('실시간 대결은 구글 로그인해야 할 수 있어', 'Live battles need a Google sign-in'),
('🔑 로그인하러 가기', '🔑 Go sign in'),
('방 만들기 (지금 곡·난이도·모디파이어로)', 'Make a room (current song, difficulty and modifiers)'),
('placeholder="방 코드 6자리" aria-label="방 코드"', 'placeholder="6-character room code" aria-label="Room code"'),
('<button class="mini" id="rbjoin">들어가기</button>', '<button class="mini" id="rbjoin">Join</button>'),
('<span>방 코드</span>', '<span>Room code</span>'),
('<button class="mini" id="rbcopy">복사</button>', '<button class="mini" id="rbcopy">Copy</button>'),
('<button class="big hide" id="rbgo">시작!</button>', '<button class="big hide" id="rbgo">Start!</button>'),
('방장이 시작하면 3초 뒤 같이 시작해. 이 창은 열어두든 닫든 상관없어', 'When the host starts, everyone starts 3 seconds later. This window can stay open or closed'),
('<button class="ghost" id="rbleave">방 나가기</button>', '<button class="ghost" id="rbleave">Leave room</button>'),
('<button class="ghost" id="turnquit">대결 방 나가기</button>', '<button class="ghost" id="turnquit">Leave the battle room</button>'),
(' // 실시간 대결: 2초마다 내 점수 올림', ' // live battle: send my score every 2 seconds'),
(' // 이 기기 플레이어 버튼은 없어짐: 원래 기록(나)으로', " // the local player button is gone: use the default player's records"),
('/* ===== 실시간 대결 (파이어베이스) =====\n   방장이 방을 만들면 6자리 코드가 나오고, 친구가 그 코드로 들어옴. 방장이 시작을 누르면 다들 3초 뒤 같은 채보로 시작.\n   치는 동안 내 점수가 2초마다 올라가서, 화면 왼쪽 위에 다른 사람 점수가 실시간으로 보임 */', "/* ===== Live battle (Firebase) =====\n   The host makes a room with a 6-character code and friends join with it. When the host starts, everyone starts the same chart 3 seconds later.\n   Your score is sent every 2 seconds, and everyone's scores show live at the top left */"),
('// 방 설정(곡·난이도·모디파이어)을 내 화면에 맞춤. 문제가 있으면 안내 문구를 돌려줌', '// match my settings to the room (song, difficulty, modifiers); returns a message if something is off'),
('if(!r)return `"${c.song.name}" 곡이 내 목록에 없어. 방장한테 💾 곡 파일 받아서 + 곡 추가로 넣고 다시 들어와줘`;', 'if(!r)return `"${c.song.name}" is not in your list. Get the 💾 song file from the host, add it with + Add song, then join again`;'),
("say('곡 여는 중')", "say('Opening the song')"),
("say('채보 맞추는 중')", "say('Matching the chart')"),
("return '채보가 아직 안 만들어졌어. 조금 있다 다시 들어와줘'", "return 'The chart is not ready yet. Join again in a moment'"),
("$('again').textContent='다시 하기';$('again').disabled=false;return r}", "$('again').textContent='Play again';$('again').disabled=false;return r}"),
("$('btmsg').textContent='방장이 방을 닫았어'", "$('btmsg').textContent='The host closed the room'"),
("$('turnsub').textContent=`⚔️ 실시간 대결 · 방 ${RB.code}`", "$('turnsub').textContent=`⚔️ Live battle · room ${RB.code}`"),

("ag.textContent='다시 대결 (다 같이 시작)'", "ag.textContent='Battle again (everyone starts)'"),
("ag.textContent='방장이 다시 시작하면 같이 시작'", "ag.textContent='Starts when the host restarts'"),
("$('btres').classList.add('hide');$('again').textContent='다시 하기';$('again').disabled=false;return}", "$('btres').classList.add('hide');$('again').textContent='Play again';$('again').disabled=false;return}"),
("function btEnd(){if(RB){BT=null;$('btres').classList.add('hide');$('again').textContent='다시 하기';", "function btEnd(){if(RB){BT=null;$('btres').classList.add('hide');$('again').textContent='Play again';"),
('// 플레이 중 왼쪽 위 실시간 점수판', '// live scoreboard at the top left during play'),
("' · 지금 판 진행 중이야. 끝나면 같이 해'", "' · a round is in progress. You join the next one'"),
("${p.hash===R.h?'같은 채보':'채보가 달라 (곡 파일 필요)'}", "${p.hash===R.h?'same chart':'different chart (song file needed)'}"),
("m.textContent='먼저 첫 화면 오른쪽 위 🔑 로그인 버튼으로 구글 로그인해줘'", "m.textContent='Sign in with Google first using the 🔑 Sign in button at the top right of the home screen'"),
("m.textContent='방 만드는 중'", "m.textContent='Making the room'"),
("m.textContent='방 만들었어! 코드를 친구한테 알려줘'", "m.textContent='Room ready! Send the code to your friends'"),
("m.textContent='방을 못 만들었어. 파이어베이스 규칙을 새로 붙여넣었는지 확인해줘'", "m.textContent='Could not make the room. Check that the new Firebase rules are pasted in'"),
("m.textContent='방 코드 6자리를 넣어줘'", "m.textContent='Enter the 6-character room code'"),
("m.textContent='방 찾는 중'", "m.textContent='Looking for the room'"),
("m.textContent='그 코드로 된 방이 없어'", "m.textContent='No room with that code'"),
("m.textContent=chartHash(ch)===c.h?'들어왔어! 방장이 시작하면 3초 뒤 같이 시작해':'들어왔는데 채보가 조금 달라. 방장한테 💾 곡 파일 받으면 똑같아져'", "m.textContent=chartHash(ch)===c.h?'You are in! When the host starts, everyone starts 3 seconds later':'You are in, but your chart is a bit different. Get the 💾 song file from the host to match'"),
("m.textContent='방에 못 들어갔어. 다시 해봐'", "m.textContent='Could not join the room. Try again'"),
("$('btmsg').textContent=ok?'방 코드 복사했어':'방 코드: '+RB.code", "$('btmsg').textContent=ok?'Room code copied':'Room code: '+RB.code"),
("$('btmsg').textContent='방에서 나왔어'", "$('btmsg').textContent='You left the room'"),
("ab.textContent=on?'👤 '+olName():'🔑 로그인'", "ab.textContent=on?'👤 '+olName():'🔑 Sign in'"),
("box.innerHTML='<small>🏆 첫 화면 오른쪽 위 🔑 로그인 버튼으로 구글 로그인하면 이 기록이 온라인 랭킹에 올라감</small>'", "box.innerHTML='<small>🏆 Sign in with Google using the 🔑 Sign in button at the top right of the home screen and records like this go on the online ranking</small>'"),
('<button class="mini wide" id="shbtn">🌐 공유 채보 둘러보기</button>', '<button class="mini wide" id="shbtn">🌐 Browse shared charts</button>'),
("b.textContent=own?'🌐 공유한 채보 업데이트':'🌐 온라인에 채보 공유'", "b.textContent=own?'🌐 Update my shared chart':'🌐 Share this chart online'"),



("// 랭킹은 데모 곡이랑 공유된 채보만. 개인 채보는 '' (랭킹 없음)", "// rankings only for the demo song and shared charts; personal charts get '' (no ranking)"),
("'<small>🏆 개인 채보라 온라인 랭킹은 없어. 🌐 온라인에 채보 공유를 하면 랭킹이 생겨</small>'", "'<small>🏆 Personal charts have no online ranking. Use 🌐 Share this chart online to get one</small>'"),
('\'<p class="info">개인 채보는 온라인 랭킹이 없어. 곡 설정에서 🌐 온라인에 채보 공유를 누르거나, 🌐 공유 채보 둘러보기에서 받은 채보로 하면 랭킹이 생겨</p>\'', '\'<p class="info">Personal charts have no online ranking. Press 🌐 Share this chart online in the song settings, or play a chart from 🌐 Browse shared charts</p>\''),
('/* ===== 온라인 채보 공유 =====\n   노래 파일은 안 올림(저작권 + 무료 요금제). 채보 다섯 난이도·BPM·구간만 올리고, 받는 사람은 같은 곡 파일이 있어야 함.\n   공유된 채보(받은 그대로, 안 바꾼 것)만 온라인 랭킹이 있고, 내가 만든 개인 채보는 랭킹 없음 */', '/* ===== Online chart sharing =====\n   Music files are never uploaded (copyright + the free plan). Only the five charts, BPM and sections go up; whoever gets it needs the same song file.\n   Only shared charts (as received, unchanged) have an online ranking; personal charts have none */'),
("$('shinfo').textContent=sh?'🌐 공유된 채보 · 온라인 랭킹 있음':'개인 채보 · 온라인 랭킹 없음 (🌐 공유하면 랭킹이 생겨)'", "$('shinfo').textContent=sh?'🌐 Shared chart · has an online ranking':'Personal chart · no online ranking (🌐 share it to get one)'"),
("st.textContent='공유하려면 첫 화면 오른쪽 위 🔑 로그인 버튼으로 구글 로그인해줘'", "st.textContent='To share, sign in with Google using the 🔑 Sign in button at the top right of the home screen'"),
('st.textContent=`공유 준비 중 ${Math.round(p*100)}%`', 'st.textContent=`Getting ready to share ${Math.round(p*100)}%`'),
("st.textContent='채보 올리는 중'", "st.textContent='Uploading the chart'"),

("st.textContent='공유 못 했어. 파이어베이스 규칙을 새로 붙여넣었는지 확인해줘'", "st.textContent='Could not share. Check that the new Firebase rules are pasted in'"),
('L.innerHTML=\'<p class="info">불러오는 중</p>\'', 'L.innerHTML=\'<p class="info">Loading</p>\''),

('<button class="mini" data-get="${escH(d.id)}">받기</button>', '<button class="mini" data-get="${escH(d.id)}">Get</button>'),
('aria-label="${escH(d.title||\'\')} 공유 지우기"', 'aria-label="Delete the shared ${escH(d.title||\'\')}"'),

('L.innerHTML=\'<p class="info">공유 채보를 못 불러왔어. 인터넷이 되는지 확인하거나 GitHub 페이지 버전(sharket1111.github.io/shiftbeat)에서 열어봐</p>\'', 'L.innerHTML=\'<p class="info">Could not load shared charts. Check your internet connection or open the GitHub Pages version (sharket1111.github.io/shiftbeat)</p>\''),
("m.textContent='채보 받는 중'", "m.textContent='Getting the chart'"),
("m.textContent='지워진 채보야'", "m.textContent='That chart was deleted'"),
("warn=' 파일이 조금 달라서 싱크가 살짝 어긋날 수 있어'", "warn=' Your file is a bit different, so the sync may be slightly off'"),

('$(\'anal\').textContent=`🌐 "${d.title}" 공유 채보 받았어! 이 채보는 온라인 랭킹이 있어.`+warn', '$(\'anal\').textContent=`🌐 Got the shared chart for "${d.title}"! This chart has an online ranking.`+warn'),
("m.textContent='채보를 못 받았어. 다시 해봐'", "m.textContent='Could not get the chart. Try again'"),
("m.textContent='공유를 지웠어'", "m.textContent='Deleted the shared chart'"),
("m.textContent='못 지웠어. 다시 해봐'", "m.textContent='Could not delete it. Try again'"),


('/* 모디파이어는 어느 난이도에서나 켜고 끌 수 있음 (익스트림·마스터는 고를 때 전부 켜진 채로 시작). 켤수록 점수 배율이 붙음 */', '/* Modifiers can be toggled at any difficulty (Extreme and Master start with all of them on). Each one adds to the score multiplier */'),
("$('gmmul').textContent=' · 점수 ×'+mulNow().toFixed(2);", "$('gmmul').textContent=' · score ×'+mulNow().toFixed(2);"),
("$('anal').textContent=`${DN[v]}는 모디파이어가 전부 켜진 채로 시작해. 끄면 점수 배율이 내려가`", "$('anal').textContent=`${DN[v]} starts with every modifier on. Turning some off lowers the score multiplier`"),
('// 모디파이어 점수 배율: 켠 것마다 더함 (원형 모드면 셔플·합체·중력 반전은 안 나와서 빠짐)', '// modifier score multiplier: each one adds (radial mode has no shuffle, merge or gravity flip, so those drop out)'),
(' // 모디파이어가 달라도 같은 랭킹 (배율 반영 점수로 비교)', ' // one ranking whatever the modifiers (compared with the multiplied score)'),
('곡·난이도별 랭킹이야. 모디파이어를 꺼도 같은 랭킹에 들어가고, 켠 만큼 점수 배율이 붙어', 'One ranking per song and difficulty. Turning modifiers off keeps you on the same ranking, and each modifier you keep on adds to your score multiplier'),

('`최고 ${top.score.toLocaleString()} · ${pl}판`:`채보 ${Object.keys(r.charts||{}).length}개 · 아직 기록 없음`', "`best ${top.score.toLocaleString()} · ${pl} play${pl===1?'':'s'}`:`${Object.keys(r.charts||{}).length} charts · no records yet`"),
('<b id="songname" class="mq">데모 비트</b>', '<b id="songname" class="mq">Demo beat</b>'),
('// 카운트다운 중에 다시 멈춤', '// pause again during the countdown'),
('// 실시간 대결 중엔 일시정지 없음', '// no pausing in a live battle'),
('// 3초 세고 다시 시작', '// count 3 seconds, then go on'),
('// 곡별 최고 등급 배지: [[난이도, 등급], ...] 중 제일 좋은 것 (같으면 더 어려운 난이도)', '// best grade badge per song: best of [[difficulty, grade], ...] (ties go to the harder one)'),

('// 긴 제목은 노래 플레이어처럼 옆으로 흐르게', '// long titles scroll sideways like a music player'),
(".concat(PRA?[['연습 모드',`${RATE}배 · 기록 저장 안 됨`]]:AUTO?[['오토 플레이','기록 저장 안 됨']]:[])", ".concat(PRA?[['Practice',`${RATE}× · records not saved`]]:AUTO?[['Autoplay','records not saved']]:[])"),
("[['정확도',acc.toFixed(1)+'%'],['모디파이어 배율','×'+MUL.toFixed(2)],['최대 콤보',stats.mc],['PERFECT',stats.p],['GREAT',stats.gr],['GOOD',stats.g],['BAD',stats.b],['MISS',stats.m],[cur.custom?'이 곡 최고 기록':'최고 기록',shown.toLocaleString()]].concat(plays?[['이 곡 플레이',plays+'판']]:[])", "[['Accuracy',acc.toFixed(1)+'%'],['Modifier multiplier','×'+MUL.toFixed(2)],['Max combo',stats.mc],['PERFECT',stats.p],['GREAT',stats.gr],['GOOD',stats.g],['BAD',stats.b],['MISS',stats.m],[cur.custom?'Best on this song':'Best',shown.toLocaleString()]].concat(plays?[['Plays on this song',plays]]:[])"),
('<button data-p="spk">🔊 스피커</button><button data-p="bt">🎧 이어폰</button>', '<button data-p="spk">🔊 Speaker</button><button data-p="bt">🎧 Earphones</button>'),
('🎯 싱크 맞추기 화면', '🎯 Sync screen'),

('<p class="optlbl">연습 구간 <b id="prlbl">', '<p class="optlbl">Practice part <b id="prlbl">'),
('<small>시작</small><input type="range" id="pra" min="0" max="60" step="0.5" value="0" aria-label="연습 구간 시작">', '<small>From</small><input type="range" id="pra" min="0" max="60" step="0.5" value="0" aria-label="Practice part start">'),
('<small>끝</small><input type="range" id="prb" min="0" max="60" step="0.5" value="60" aria-label="연습 구간 끝">', '<small>To</small><input type="range" id="prb" min="0" max="60" step="0.5" value="60" aria-label="Practice part end">'),
('<p class="optlbl">속도</p>\n     <div class="seg full" id="prr"><button data-v="0.5">0.5배</button><button data-v="0.75">0.75배</button><button data-v="1">1배</button></div>', '<p class="optlbl">Speed</p>\n     <div class="seg full" id="prr"><button data-v="0.5">0.5×</button><button data-v="0.75">0.75×</button><button data-v="1">1×</button></div>'),
('🔁 끝나면 구간 처음부터 반복 <b id="prlv">켜짐</b>', '🔁 Loop the part when it ends <b id="prlv">on</b>'),
('<h1 style="font-size:40px">싱크 맞추기</h1>', '<h1 style="font-size:40px">Sync</h1>'),
('<p class="sub" id="cmsg">지금 쓰는 소리(스피커나 이어폰)를 고르고 시작 눌러</p>', '<p class="sub" id="cmsg">Pick what you\'re listening on (speaker or earphones) and press Start</p>'),
('<span class="cl">빨리</span><span class="cr">늦게</span>', '<span class="cl">early</span><span class="cr">late</span>'),
('aria-label="싱크 확인 화면: 노트가 판정선에 닿을 때 딸깍 소리가 나면 맞은 거야"', 'aria-label="Sync check: you\'re synced when the click plays as the note touches the line"'),
('<button class="big" id="calgo">시작</button><button class="ghost" id="ccancel">닫기</button>', '<button class="big" id="calgo">Start</button><button class="ghost" id="ccancel">Close</button>'),
('// 판정 범위(초): PERFECT·GREAT·GOOD·BAD, 그 밖은 MISS. FLW: 플릭 노트 쓸어올릴 시간', '// judgment windows (s): PERFECT, GREAT, GOOD, BAD, anything later is MISS. FLW: time to swipe a flick note'),
('// 판정별 점수, 정확도 비중', '// points per judgment, accuracy weight'),
('// 연습 모드: PR은 메뉴 설정, PRA는 지금 판에 쓰는 값. SEG0=startAt 순간의 곡 시각, RATE=배속', '// practice: PR = menu settings, PRA = values for this run. SEG0 = song time at startAt, RATE = speed'),
('// BAD: 쳤지만 콤보는 끊김', '// BAD: hit, but the combo breaks'),
('// 연습 모드 반복이면 구간 처음부터', '// practice loop: back to the start of the part'),
('g.fillText(`연습 ${RATE}배 · ${PRN}회차`', 'g.fillText(`Practice ${RATE}× · round ${PRN}`'),
("g.fillText(PRN>1?`${PRN}회차`:'연습 시작'", "g.fillText(PRN>1?`Round ${PRN}`:'Practice'"),
('/* 싱크 맞추기 화면\n   1) 탭: 0.6초마다 딸깍, 실제로 들린 시각과 탭한 시각 차이의 중간값을 싱크로 씀\n   2) 확인: 노트가 판정선에 닿을 때 딸깍이 나는지 눈으로 보면서 ±5ms씩 미세 조정\n   스피커/이어폰 싱크는 따로 저장 */', '/* Sync screen\n   1) tap: a click every 0.6 s; the median of (tap time - heard time) becomes the sync\n   2) check: watch notes hit the line on each click and fine-tune by ±5 ms\n   speaker and earphone sync are saved separately */'),
("$('cbig').textContent='준비';$('cstat').textContent='';", "$('cbig').textContent='Ready';$('cstat').textContent='';"),
("'지금 쓰는 소리(스피커나 이어폰)를 고르고 시작 눌러. 블루투스 이어폰은 딜레이가 커서 따로 맞추는 게 좋아'", "'Pick what you\\'re listening on (speaker or earphones) and press Start. Bluetooth earphones lag a lot, so sync them separately'"),
("$('calgo').textContent='시작';$('ccancel').textContent='닫기';", "$('calgo').textContent='Start';$('ccancel').textContent='Close';"),
("$('cbig').textContent='듣는 중';$('cstat').textContent='';", "$('cbig').textContent='Listening';$('cstat').textContent='';"),
("'딸깍 소리에 맞춰서 화면 아무 데나 탭하거나 아무 키나 눌러. 처음 4번은 박자 익히기, 그다음 8번 치면 끝'", "'Tap anywhere or press any key on each click. The first 4 are warm-up, then 8 more and you\\'re done'"),
("$('ccancel').textContent='취소';", "$('ccancel').textContent='Cancel';"),
("$('calgo').textContent='다시 재기';$('ccancel').textContent='닫기';", "$('calgo').textContent='Measure again';$('ccancel').textContent='Close';"),
("`흔들림 ±${q}ms · `+(q<=20?'아주 일정하게 쳤어':q<=45?'괜찮게 쳤어':'좀 들쭉날쭉해. 한 번 더 재보는 걸 추천')", "`Spread ±${q}ms · `+(q<=20?'very steady':q<=45?'pretty steady':'a bit uneven, measuring again is a good idea')"),
("'노트가 판정선에 닿을 때 딸깍 소리가 나면 맞은 거야. 노트가 늦게 닿으면 −, 빨리 닿으면 +로 조금씩 바꿔봐'", "'You\\'re synced when the click plays as the note touches the line. If the note lands late press −, if early press +'"),
("$('calgo').textContent='처음부터 다시 재기';$('ccancel').textContent='저장하고 닫기';", "$('calgo').textContent='Measure again from scratch';$('ccancel').textContent='Save and close';"),
("x.fillText('딸깍 = 노트가 선에 닿는 순간'", "x.fillText('click = note touches the line'"),
('/* 연습 모드 패널 */', '/* practice panel */'),

("$('prlv').textContent=PR.loop?'켜짐':'꺼짐';", "$('prlv').textContent=PR.loop?'on':'off';"),
('(all?`<div class="win">${tie?\'🤝 무승부!\':`👑 ${escH(top.name)} 승리!`}</div>`:\'<div class="olhead">⏳ 다른 사람 끝나길 기다리는 중</div>\')+rs.map((p,i)=>`${i+1}등 ${escH(p.name)} <b>${(p.score||0).toLocaleString()}</b>점`+(p.done?` · ${escH(gName(p.rank))} · ${p.acc}%`:\' · 플레이 중\'))', '(all?`<div class="win">${tie?\'🤝 Draw!\':`👑 ${escH(top.name)} wins!`}</div>`:\'<div class="olhead">⏳ Waiting for the others to finish</div>\')+rs.map((p,i)=>`#${i+1} ${escH(p.name)} <b>${(p.score||0).toLocaleString()}</b> pts`+(p.done?` · ${escH(gName(p.rank))} · ${p.acc}%`:\' · playing\'))'),
('`${DN[my.diff]} 최고 기록: ${gName(o.rank)} · ${o.score.toLocaleString()}점 · 콤보 ${o.combo} · 정확도 ${o.acc}% · ${o.plays}판`:`${DN[my.diff]} 기록 없음. 한 판 하면 여기 저장돼`', "`${DN[my.diff]} best: ${gName(o.rank)} · ${o.score.toLocaleString()} pts · combo ${o.combo} · accuracy ${o.acc}% · ${o.plays} play${o.plays===1?'':'s'}`:`No ${DN[my.diff]} record yet. Play once and it's saved here`"),
('title="최고 등급 ${gName(b[1])} (', 'title="Best grade ${gName(b[1])} ('),

('// 등급 이름: 저장값(SS~D)은 그대로, 화면에만 우주 이름', '// grade names: stored codes (SS to D) stay, only the screen shows the space names'),
('/* 등급 아이콘: 직접 그린 SVG. 위 등급일수록 빛(후광)이 세짐 */', '/* grade icons: hand-drawn SVG, higher grades glow more */'),



('// 등급 기준: 이 판 만점 대비 점수 비율 (GALAXY는 풀콤)', "// grade thresholds: score as a share of this run's max score (GALAXY is a full combo)"),
('// 콤보 배율: 콤보가 이만큼 이상이면 점수 ×배율', '// combo multiplier: at this combo or more, points × multiplier'),
('/* 이 판 만점: 모든 노트·롱노트 틱·롱노트 끝을 PERFECT로 받고 콤보 배율까지 다 받았을 때 */', '/* max score for this run: every note, hold tick and hold end PERFECT with full combo multipliers */'),
("`${gName(r)} · ${gName(nx[0])}까지 ${Math.ceil(nx[1]*MAXS-score).toLocaleString()}점`:`${gName('SS')} 달성! 풀콤이면 ${gName('FC')}, 올퍼펙트면 ${gName('AP')}`", "`${gName(r)} · ${Math.ceil(nx[1]*MAXS-score).toLocaleString()} to ${gName(nx[0])}`:`${gName('SS')} reached! Full combo for ${gName('FC')}, all PERFECT for ${gName('AP')}`"),
('// 올퍼펙트 UNIVERSE, GOOD 이상 풀콤 GALAXY', '// all PERFECT is UNIVERSE, a full combo with GOOD or better is GALAXY'),
("GDESC={AP:'우주 · 올퍼펙트 (전부 PERFECT)',FC:'은하 · GOOD 이상으로 풀콤보',SS:'초신성 · 만점의 95% 이상',S:'신성 · 만점의 90% 이상',A:'별 · 만점의 80% 이상',B:'혜성 · 만점의 65% 이상',C:'유성 · 만점의 45% 이상',D:'우주 먼지 · 만점의 45% 미만'}", "GDESC={AP:'all PERFECT',FC:'full combo with GOOD or better',SS:'95% of the max score or more',S:'90% of the max score or more',A:'80% of the max score or more',B:'65% of the max score or more',C:'45% of the max score or more',D:'under 45% of the max score'}"),

("st.textContent=did?'🌐 온라인에 공유했어! 드라이브 노래도 같이 걸어놨어. 친구는 🌐 공유 채보에서 받기만 누르면 돼':'🌐 온라인에 공유했어! 이제 이 채보로 랭킹이 생겨. 같은 곡 파일 있는 친구는 🌐 공유 채보에서 받으면 돼'", "st.textContent=did?'🌐 Shared online with the Drive song! Friends just press Get in 🌐 Browse shared charts':'🌐 Shared online! This chart now has a ranking. Friends with the same song file can get it from 🌐 Browse shared charts'"),
("${have?'✓ 내 목록에 있음':d.drive?'🔗 드라이브에서 노래까지 받기':near?'비슷한 곡 있음':'곡 파일 필요'}", "${have?'✓ in your list':d.drive?'🔗 song comes from Google Drive':near?'similar song in your list':'song file needed'}"),
('m.innerHTML=`"${escH(d.title)}" 곡 파일이 내 목록에 없어. 같은 노래 파일을 + 곡 추가로 넣고 다시 받아줘`', 'm.innerHTML=`"${escH(d.title)}" is not in your list. Add the same song file with + Add song, then get it again`'),

('aria-label="구글 드라이브 노래 링크"', 'aria-label="Google Drive song link"'),
('<input type="checkbox" id="drvok"> 내가 만들었거나 공유해도 되는 곡이야</label>', '<input type="checkbox" id="drvok"> I made this song or I\'m allowed to share it</label>'),

('/* 구글 드라이브 노래: 공유할 때 링크의 파일 ID만 저장, 받을 때 Drive API 키로 공개 파일을 받아옴 */', '/* Google Drive songs: sharing stores only the file ID from the link; getting downloads the public file with a Drive API key */'),
('// 구글 클라우드에서 만든 API 키 (Drive API 전용 + sharket1111.github.io에서만 쓰게 제한)', '// API key from Google Cloud (Drive API only, limited to sharket1111.github.io)'),
('st.textContent=\'드라이브 링크를 못 알아봤어. 드라이브에서 "링크 복사"한 주소를 그대로 붙여넣어줘\'', 'st.textContent=\'That Drive link didn\\\'t work. Paste the address from "Copy link" in Drive as is\''),
('st.textContent=\'드라이브 노래를 같이 올리려면 "공유해도 되는 곡이야"에 체크해줘\'', 'st.textContent=\'To share the Drive song too, tick "allowed to share it"\''),
('// 드라이브에서 노래 받아서 곡 추가처럼 넣기', '// download the song from Drive and add it like + Add song'),
("m.textContent='드라이브에서 노래 받는 중';", "m.textContent='Downloading the song from Drive';"),
('m.textContent=`드라이브에서 노래 받는 중 ${Math.round(p*100)}%`', 'm.textContent=`Downloading the song from Drive ${Math.round(p*100)}%`'),
('m.innerHTML=`노래를 자동으로 못 받았어${err&&err.message===\'nokey\'?\' (아직 드라이브 연결 설정 전이야)\':\'\'}. 아래 버튼으로 드라이브에서 받은 다음 + 곡 추가로 넣고, 다시 받기 누르면 채보가 붙어<br><a class="drvopen" href="${driveView(did)}" target="_blank" rel="noopener">🔗 드라이브에서 열기</a>`', 'm.innerHTML=`Couldn\'t download the song automatically${err&&err.message===\'nokey\'?\' (Drive isn\\\'t set up yet)\':\'\'}. Download it from Drive with the button below, add it with + Add song, then press Get again and the charts attach<br><a class="drvopen" href="${driveView(did)}" target="_blank" rel="noopener">🔗 Open in Drive</a>`'),
("m.textContent='받은 노래 분석 중';", "m.textContent='Analyzing the downloaded song';"),
('m.innerHTML=`받은 파일을 노래로 못 읽었어. 드라이브에서 직접 받아서 + 곡 추가로 넣어줘<br><a class="drvopen" href="${driveView(did)}" target="_blank" rel="noopener">🔗 드라이브에서 열기</a>`', 'm.innerHTML=`Couldn\'t read the downloaded file as a song. Download it from Drive yourself and add it with + Add song<br><a class="drvopen" href="${driveView(did)}" target="_blank" rel="noopener">🔗 Open in Drive</a>`'),
("warn=' 올린 사람 파일이랑 크기가 조금 달라서 싱크가 살짝 어긋날 수 있어'", "warn=' The file size differs a little from the uploader\\'s, so sync may be slightly off'"),
('// 곡 추가: 파일 읽고 박자 분석해서 최근 목록에 넣음. 성공하면 true', '// add song: read the file, analyze the beat and put it in recents. true on success'),

('// 판정선 모양 = 노트 모양 (노트 그리는 함수를 여기서도 씀)', '// receptor shape = note shape (reuses the note drawing function)'),
('// 롱노트 누르는 중(끝나는 순간 포함)엔 롱노트랑 같은 쪽 절반에 노트 안 둠 → 반대쪽 절반으로 옮김 (두 손가락용)', "// while a long note is held (and right as it ends) no other note goes on the long note's half; it moves to the other half (for two-finger play)"),
('// 메아리 구간: 어려움까진 마디 앞 2박에만 노트 (뒤 2박은 메아리 자리), 마디당 개수는 난이도별 (나머지는 echoTune이 채움)', '// echo section: up to Hard notes only in the first 2 beats of a bar (the last 2 are for echoes); count per bar depends on difficulty (echoTune fills the rest)'),
('// 익스트림·마스터는 메아리 구간 하나 더', '// Extreme and Master get one more echo section'),
('/* 메아리 구간 난이도: 마디당 노트 수를 난이도에 맞게 채움.\n   어려움까지는 앞 2박만 (뒤 2박은 메아리 자리라 두 손가락으로 칠 수 있음),\n   익스트림부터는 마디 전체에 노트가 와서 메아리랑 겹침, 마스터는 메아리가 반대쪽 레인으로 돌아옴 */', '/* Echo section difficulty: fills each bar with a note count that fits the difficulty.\n   Up to Hard only the first 2 beats (the last 2 are for echoes, so two fingers can play it),\n   from Extreme notes fill the whole bar and overlap the echoes, and on Master echoes come back in the opposite lane */'),
('친 박자가 2박 뒤에 반대쪽 레인으로 돌아옴', 'What you hit comes back 2 beats later in the opposite lane'),
('// 마지막 마디 뒤쪽은 메아리가 구간 밖이라 비워둠', '// the back half of the last bar stays empty since its echoes would fall outside the section'),

('// 많으면 엇박부터 뺌', '// too many: drop off-beats first'),
('// 레인 정하기: 2박 전에 친 노트의 메아리가 떨어지는 레인은 피하고, 바로 앞 노트랑 다른 레인 (어려움까진 좌우 번갈아)', '// pick lanes: avoid the lane where the echo of the note 2 beats earlier lands, differ from the previous note (alternate sides up to Hard)'),

('플릭 노트: 겹꺾쇠 붙은 노트는 친 다음 바로 꺾쇠 방향으로 쓸어올려야 판정이 들어감. 폰은 친 손가락 그대로 쓸기, PC는 레인 키 + 플릭 키(기본 스페이스), 아니면 같은 레인 키를 빠르게 한 번 더. 0.3초 안에 안 하면 MISS', 'Flick notes: after hitting a note with a double chevron, swipe toward the chevron right away to lock in the judgment. On a phone, swipe with the same finger; on PC, press the lane key + the flick key (Space by default), or tap the same lane key again quickly. Miss it within 0.3 s and it counts as a MISS'),

('<select id="rbsong" aria-label="대결 곡"></select>', '<select id="rbsong" aria-label="Battle song"></select>'),

('<div class="chips" id="rbmod"><button data-k="hold">롱노트</button><button data-k="shuffle">셔플</button><button data-k="echo">메아리</button><button data-k="flip">중력 반전</button><button data-k="merge">합체</button><button data-k="bounce">플릭</button><button data-k="radial">원형</button></div>', '<div class="chips" id="rbmod"><button data-k="hold">Long notes</button><button data-k="shuffle">Shuffle</button><button data-k="echo">Echo</button><button data-k="flip">Gravity flip</button><button data-k="merge">Merge</button><button data-k="bounce">Flick</button><button data-k="radial">Circle</button></div>'),
('// 멈췄다 풀린 직후엔 출력 시각이 옛날 값이라 버림 (안 그러면 노래가 앞으로 튀어서 노트가 전부 MISS)', '// right after unpausing the output timestamp is stale, so ignore it (otherwise the song jumps ahead and every note is a MISS)'),
('// 소리가 진짜 다시 나기 시작한 다음에 플레이 재개', '// resume play only once audio is actually running again'),
('// PC: 플릭 노트는 같은 키를 빠르게 한 번 더 눌러도 됨', '// PC: a flick note can also be done by tapping the same key again quickly'),
('// 방 설정 요약 문자열: 둘이 같으면 같은 설정', '// room settings signature: equal strings mean equal settings'),
('// 버튼 누를 때 소리 미리 깨워둠 (시작할 때 렉 방지)', '// wake audio on a button press (prevents lag at start)'),
('// 서버 시계랑 내 시계 차이: 두 기기가 같은 순간에 시작하려고 씀', '// offset between the server clock and mine, so both devices start at the same moment'),
('// 방장: 로비에서 곡·난이도·모디파이어 바꾸면 방에 바로 올림', '// host: song/difficulty/modifier changes in the lobby go to the room right away'),
('// 채보 만드는 중이면 조금 있다 다시', '// chart still being made: try again shortly'),
("'방 설정 바꿨어. 친구 화면에도 바로 바뀌어'", "'Room settings changed. Your friends see it right away'"),
("'방 설정을 못 바꿨어. 파이어베이스 규칙을 새로 붙여넣었는지 확인해줘'", "'Couldn\\'t change room settings. Check that you pasted the new Firebase rules'"),
('// 참가자: 방장이 바꾼 설정을 내 화면에 맞춤 (플레이 중이면 끝나고)', "// player: match the host's new settings (after the current play if playing)"),
("'방장이 방 설정을 바꿨어'", "'The host changed the room settings'"),
('// 정해진 시각(서버 시계 기준)에 다 같이 시작. 내 설정이 방이랑 다르면 먼저 맞춤', '// everyone starts at the set time (server clock). If my settings differ from the room, match them first'),
("'시작을 못 했어. 파이어베이스 규칙을 새로 붙여넣었는지 확인해줘'", "'Couldn\\'t start. Check that you pasted the new Firebase rules'"),
('// 로비 방 설정: 방장은 곡·난이도·모디파이어를 여기서 바로 바꿈, 참가자는 보기만', '// lobby room settings: the host changes song/difficulty/modifiers here, others just see them'),
("{hold:'롱노트',shuffle:'셔플',echo:'메아리',flip:'중력 반전',merge:'합체',bounce:'플릭'}", "{hold:'Long notes',shuffle:'Shuffle',echo:'Echo',flip:'Gravity flip',merge:'Merge',bounce:'Flick'}"),
("concat(c.R?['원형']:[])", "concat(c.R?['Circle']:[])"),
("`🎵 ${c.song?c.song.name:'데모 비트'} · ${DN[c.diff]||''} · 모디파이어: ${mods.length?mods.join(', '):'없음'}`", "`🎵 ${c.song?c.song.name:'Demo beat'} · ${DN[c.diff]||''} · Modifiers: ${mods.length?mods.join(', '):'none'}`"),
("host?'여기서 바꾸면 친구 화면도 바로 바뀌어':'방장이 바꾸면 같이 바뀌어'", "host?'Changes here show up on your friends\\' screens right away':'Follows whatever the host picks'"),

("m.textContent='곡 여는 중'", "m.textContent='Opening song'"),
("m.textContent='곡 바꿨어'", "m.textContent='Song changed'"),
("m.textContent='그 곡을 못 열었어'", "m.textContent='Couldn\\'t open that song'"),

("DN={easy:'쉬움',normal:'보통',mid:'어려움',hard:'익스트림',extreme:'마스터',master:'그랜드마스터'}", "DN={easy:'Easy',normal:'Normal',mid:'Hard',hard:'Extreme',extreme:'Master',master:'Grandmaster'}"),
('메아리 노트: 메아리 구간에서 내가 친 박자가 2박 뒤에 점선 노트로 돌아옴 (그랜드마스터는 반대쪽 레인으로). 난이도가 높을수록 노트가 많아지고 마스터부터는 메아리랑 겹쳐서 옴. 헛친 것도 돌아오니까 막 누르면 손해', "Echo notes: in echo sections, whatever you hit comes back 2 beats later as a dotted note (on Grandmaster, in the opposite lane). Higher difficulties have more notes, and from Master they overlap the echoes. Misses come back too, so don't mash"),

('<button data-v="easy">쉬움<em>Lv -</em></button><button data-v="normal">보통<em>Lv -</em></button><button data-v="mid">어려움<em>Lv -</em></button><button data-v="hard">익스트림<em>Lv -</em></button><button data-v="extreme">마스터<em>Lv -</em></button><button data-v="master">그랜드<wbr>마스터<em>Lv -</em></button>', '<button data-v="easy">Easy<em>Lv -</em></button><button data-v="normal">Normal<em>Lv -</em></button><button data-v="mid">Hard<em>Lv -</em></button><button data-v="hard">Extreme<em>Lv -</em></button><button data-v="extreme">Master<em>Lv -</em></button><button data-v="master">Grand<wbr>master<em>Lv -</em></button>'),
('// 난이도: 저장된 기록·채보·랭킹이 안 깨지게 안쪽 이름(키)은 그대로 두고 화면 이름만 한 칸씩 올림.\n// mid = 새 어려움, hard = 익스트림(옛 어려움), extreme = 마스터(옛 익스트림), master = 그랜드마스터(옛 마스터)', '// Difficulty: internal keys stay as they were so saved records, charts and rankings keep working; only the names shown moved up one step.\n// mid = new Hard, hard = Extreme (old Hard), extreme = Master (old Extreme), master = Grandmaster (old Master)'),

('// 20 넘게도 나옴', '// can go above 20'),
('// 화면에 보이는 Lv: 위 난이도는 항상 아래 난이도보다 1 이상 높게', '// shown Lv: each difficulty is always at least 1 above the one below'),
('// 원형 모드는 보너스 없음', '// circle mode gives no bonus'),
('// 새 어려움(mid): 보통에 있는 노트는 다 남기고, 익스트림(옛 어려움)에만 있는 노트는 하나 건너 하나 더함 → 노트 수가 딱 둘 사이', '// new Hard (mid): keep every Normal note and add every other note that only Extreme (old Hard) has, so the count lands in between'),
('// 보통에만 있는 노트도 넣음', '// also include notes only Normal has'),
('// 새 어려움: 보통 노트는 다 남기고, 어려움 원본에만 있는 노트는 하나 건너 하나', '// new Hard: keep every Normal note, and every other note that only the original Hard chart has'),





('// 폰 햄버거 메뉴', '// phone hamburger menu'),

('<h2 id="ach">👤 프로필</h2><button id="acclose" aria-label="프로필 창 닫기">', '<h2 id="ach">👤 Profile</h2><button id="acclose" aria-label="Close profile">'),
('<button class="mini" id="dybtn">📅 데일리 챌린지</button><button class="mini" id="pfbtn">👤 프로필·업적</button>', '<button class="mini" id="dybtn">📅 Daily challenge</button><button class="mini" id="pfbtn">👤 Profile & badges</button>'),


('<label class="mini" for="pffile">📷 프로필 사진</label><button class="mini" id="pfdel">사진 빼기</button>', '<label class="mini" for="pffile">📷 Profile photo</label><button class="mini" id="pfdel">Remove photo</button>'),


('<p class="optlbl">🏅 업적 <small id="achcount"></small></p>', '<p class="optlbl">🏅 Badges <small id="achcount"></small></p>'),


('id="dygo">도전하기</button>', 'id="dygo">Play it</button>'),
('<p class="optlbl">🏆 오늘 랭킹</p>', '<p class="optlbl">🏆 Today\'s ranking</p>'),


('aria-label="곡 위치"><span id="edn">노트 0개</span>', 'aria-label="Song position"><span id="edn">0 notes</span>'),
('<button data-v="4">1/4박</button><button data-v="2">1/2박</button><button data-v="1">1박</button>', '<button data-v="4">1/4 beat</button><button data-v="2">1/2 beat</button><button data-v="1">1 beat</button>'),



('id="edsave">이 난이도 채보로 저장</button>', 'id="edsave">Save as this difficulty\'s chart</button>'),
("'🏅 업적 달성: <b>대결왕</b> · 이름 색도 생겼어'", "'🏅 Badge unlocked: <b>Battle King</b> · new name color too'"),
("const chartTitle=ch=>DAILY.on?('📅 데일리 '", "const chartTitle=ch=>DAILY.on?('📅 Daily '"),
('/* ===== 37차: 판정 그래프 · 고스트 · 데일리 챌린지 · 업적/칭호/프로필 · 채보 에디터 ===== */', '/* ===== round 37: timing graph · ghost · daily challenge · badges/titles/profile · chart editor ===== */'),
('// --- 판정 분포 그래프 + 싱크 추천 ---', '// --- timing spread graph + sync suggestion ---'),
('rec=`<p>${med>0?\'조금 늦게\':\'조금 빨리\'}치는 편이야. 싱크를 ${sg(off)}ms → <b>${sg(nv)}ms</b>로 바꾸면 딱 맞을 거야</p><button class="mini" id="hgset" data-v="${nv}">추천대로 싱크 바꾸기</button>`', 'rec=`<p>You tend to hit a little ${med>0?\'late\':\'early\'}. Changing sync from ${sg(off)}ms to <b>${sg(nv)}ms</b> should line it up</p><button class="mini" id="hgset" data-v="${nv}">Use the suggested sync</button>`'),
("rec='<p>타이밍 딱 좋아. 싱크는 지금 그대로 둬도 돼</p>'", "rec='<p>Timing looks great. Your sync is fine as it is</p>'"),
('<b>🎯 판정 분포</b><svg viewBox="0 0 300 74" role="img" aria-label="빨리 친 것과 늦게 친 것 분포">', '<b>🎯 Timing spread</b><svg viewBox="0 0 300 74" role="img" aria-label="Spread of early and late hits">'),
('font-size="9">빠름 -150ms</text>', 'font-size="9">early -150ms</text>'),
('font-size="9">+150ms 늦음</text>', 'font-size="9">+150ms late</text>'),
('<p>평균 ${sg(avg)}ms · 빨리 친 거 ${Math.round(100*early/n)}% · 늦게 친 거 ${Math.round(100*late/n)}%</p>', '<p>Average ${sg(avg)}ms · early ${Math.round(100*early/n)}% · late ${Math.round(100*late/n)}%</p>'),
("b.textContent='싱크 바꿨어'", "b.textContent='Sync changed'"),
('// --- 고스트: 1초마다 점수 기록, 내 최고 기록이나 랭킹 1등 점수 흐름을 같이 보여줌 ---', '// --- ghost: score sampled every second, shows your best run or the #1 run alongside'),
("who:'내 최고'}", "who:'My best'}"),
("who:'1등 '+String", "who:'#1 '+String"),
('// --- 업적 · 칭호 · 이름 색 · 프로필 ---', '// --- badges · titles · name colors · profile ---'),
("['first','🎵','새내기','아무 곡이나 한 판 끝내기'],['p10','🔁','단골','10판 플레이'],['p100','🔥','중독자','100판 플레이','#ff8a1f'],", "['first','🎵','Rookie','Finish any song'],['p10','🔁','Regular','Play 10 times'],['p100','🔥','Addict','Play 100 times','#ff8a1f'],"),
("['c100','⛓️','콤보 장인','한 판에 콤보 100'],['c500','💥','콤보 괴물','한 판에 콤보 500'],", "['c100','⛓️','Combo Pro','100 combo in one run'],['c500','💥','Combo Monster','500 combo in one run'],"),
("['fc','🌌','갤럭시 탐험가','GALAXY 받기 (GOOD 이상 풀콤보)','#5ff0ff'],['ap','🌈','우주 그 자체','UNIVERSE 받기 (올퍼펙트)','#ffe14d'],", "['fc','🌌','Galaxy Explorer','Get GALAXY (full combo, GOOD or better)','#5ff0ff'],['ap','🌈','The Universe','Get UNIVERSE (all perfect)','#ffe14d'],"),
("['flip','🙃','중력 무시','중력 반전 켜고 SUPERNOVA 이상'],['echo','🔁','메아리 장인','메아리 켜고 SUPERNOVA 이상'],['allmod','🧠','뇌정지 극복','모디파이어 전부 켜고 NOVA 이상'],", "['flip','🙃','Gravity Defier','SUPERNOVA or better with gravity flip on'],['echo','🔁','Echo Master','SUPERNOVA or better with echo on'],['allmod','🧠','Brain Unfrozen','NOVA or better with every modifier on'],"),
("['radial','⭕','빙글빙글','원형 모드로 STAR 이상'],['gm','👑','그랜드마스터','그랜드마스터 난이도 STAR 이상','#b49bff'],", "['radial','⭕','Spinner','STAR or better in circle mode'],['gm','👑','Grandmaster','STAR or better on Grandmaster','#b49bff'],"),
("['daily','📅','출석 체크','데일리 챌린지 도전'],['daily7','🗓️','개근상','데일리 챌린지 7일 도전','#7dffb0'],", "['daily','📅','Checked In','Play a daily challenge'],['daily7','🗓️','Perfect Attendance','Play daily challenges on 7 days','#7dffb0'],"),
("['win','⚔️','대결왕','실시간 대결에서 1등','#ff5fa8'],['ghost','👻','나를 넘어서','고스트 이기기'],['maker','✏️','작곡가','채보 에디터로 채보 저장'],['share','🌐','나눔왕','채보 공유하기']", "['win','⚔️','Battle King','Win a live battle','#ff5fa8'],['ghost','👻','Beyond Myself','Beat a ghost'],['maker','✏️','Composer','Save a chart in the chart editor'],['share','🌐','Generous','Share a chart']"),
("const COLORS=[['','기본 흰색'],...ACHS.filter(a=>a[4]).map(a=>[a[4],a[2]+' 색'])];", "const COLORS=[['','Plain white'],...ACHS.filter(a=>a[4]).map(a=>[a[4],a[2]+' color'])];"),
('lines.push(`👻 고스트(${escH(GHO.who)}) ${GHO.s.toLocaleString()}점을 이겼어!`);else if(lost)lines.push(`👻 고스트(${escH(GHO.who)}) ${GHO.s.toLocaleString()}점까지 ${(GHO.s-score+1).toLocaleString()}점 모자라`);', 'lines.push(`👻 You beat the ghost (${escH(GHO.who)}, ${GHO.s.toLocaleString()})!`);else if(lost)lines.push(`👻 ${(GHO.s-score+1).toLocaleString()} short of the ghost (${escH(GHO.who)}, ${GHO.s.toLocaleString()})`);'),
("lines.push(`🏅 업적 달성: <b>${escH(a[2])}</b> · ${escH(a[3])}${a[4]?' · 이름 색도 생겼어':''}`)", "lines.push(`🏅 Badge unlocked: <b>${escH(a[2])}</b> · ${escH(a[3])}${a[4]?' · new name color too':''}`)"),
('// 프로필(이름·사진·칭호·이름 색): 온라인이면 users 문서에 저장해서 랭킹·대결에서 다른 사람한테도 보임', '// profile (name, photo, title, name color): saved in the users doc when online so others see it in rankings and battles'),
("$('olmsg').textContent='프로필 사진·칭호·이름 색은 새 파이어베이스 규칙을 붙여넣어야 다른 사람한테 보여'", "$('olmsg').textContent='Others will see your photo, title and name color once the new Firebase rules are pasted'"),
("'🏷️ '+PF.t:'칭호 없음'", "'🏷️ '+PF.t:'No title'"),
('\' class="on"\':\'\'}>없음</button>`', '\' class="on"\':\'\'}>None</button>`'),
('${ok?\'\':\' (업적 필요)\'}" aria-label="${escH(nm)}${ok?\'\':\' 잠김\'}"', '${ok?\'\':\' (badge needed)\'}" aria-label="${escH(nm)}${ok?\'\':\' locked\'}"'),
('· ${ACH.plays||0}판`', '· ${ACH.plays||0} plays`'),
("$('olmsg').textContent='프로필 사진 바꿨어 (작게 줄여서 저장해)'", "$('olmsg').textContent='Profile photo changed (saved small)'"),
("$('olmsg').textContent='그 사진은 못 읽었어'", "$('olmsg').textContent='Couldn\\'t read that picture'"),
('// --- 데일리 챌린지: 한국 날짜 기준으로 모두 같은 곡·난이도·모디파이어 ---', '// --- daily challenge: same song, difficulty and modifiers for everyone, by Korean date ---'),

('// 공유된 곡 중 드라이브 링크 있는 곡에서 하나 (그날 0시 전에 올라온 것만, 모두 같은 곡이 나오게)', '// one shared song with a Drive link (only ones uploaded before that day began, so everyone gets the same)'),
("const MODN={hold:'롱노트',shuffle:'셔플',echo:'메아리',flip:'중력 반전',merge:'합체',bounce:'플릭'};", "const MODN={hold:'Long notes',shuffle:'Shuffle',echo:'Echo',flip:'Gravity flip',merge:'Merge',bounce:'Flick'};"),
("$('dyinfo').textContent='오늘의 챌린지 고르는 중'", "$('dyinfo').textContent='Picking today\\'s challenge'"),
(".concat(c.R?['원형 모드']:[])", ".concat(c.R?['Circle mode']:[])"),

('L.innerHTML=\'<p class="info">랭킹 불러오는 중</p>\';\n try{await fbLoad();const rs=', 'L.innerHTML=\'<p class="info">Loading ranking</p>\';\n try{await fbLoad();const rs='),
('L.innerHTML=\'<p class="info">온라인 랭킹은 GitHub 페이지 버전에서 로그인하면 보여</p>\'', 'L.innerHTML=\'<p class="info">The online ranking shows when you log in on the GitHub Pages version</p>\''),
("m.textContent='실시간 대결 방에 있을 땐 데일리 챌린지를 못 해. 방에서 먼저 나와줘'", "m.textContent='You can\\'t play the daily challenge while in a battle room. Leave the room first'"),
("m.textContent='오늘의 곡 받는 중'", "m.textContent='Getting today\\'s song'"),
("m.textContent='채보 만드는 중이야. 잠깐 있다가 다시 눌러줘'", "m.textContent='Still making the chart. Tap again in a moment'"),
("m.textContent='데일리 챌린지를 못 열었어. 다시 해봐'", "m.textContent='Couldn\\'t open the daily challenge. Try again'"),
('// --- 채보 에디터: 노래 들으면서 레인 눌러서 노트 찍기 (내 노래만) ---', '// --- chart editor: tap lanes while the song plays to place notes (your own songs only) ---'),
(' // 귀에 들리는 위치 (싱크 설정 반영)', ' // the position you actually hear (uses the sync setting)'),
("$('anal').textContent='채보 에디터는 내가 넣은 곡에서만 돼'", "$('anal').textContent='The chart editor only works on songs you added'"),
("$('anal').textContent='자동 채보가 먼저 만들어져야 해. 잠깐만!'", "$('anal').textContent='The auto chart has to be made first. One sec!'"),



(' // 0.75박 넘게 누르면 롱노트', ' // held longer than 0.75 beat → long note'),
("$('edn').textContent=`노트 ${n}개`", "$('edn').textContent=`${n} notes`"),

("confirm('찍은 노트를 전부 지울까?')", "confirm('Clear all the notes you placed?')"),
("m.textContent='노트를 조금 더 찍어줘 (4개 이상)'", "m.textContent='Place a few more notes (4 or more)'"),
("m.textContent=`저장했어! ${DN[my.diff]}에서 이 채보로 플레이돼. 자동 채보로 돌아가려면 '채보 새로 만들기'를 눌러`+(got?' · 🏅 업적 달성: 작곡가':'')", "m.textContent=`Saved! ${DN[my.diff]} now plays this chart. To go back to the auto chart, tap 'Rebuild chart'`+(got?' · 🏅 Badge unlocked: Composer':'')"),
('aria-label="곡 설정 (원형 모드·BPM·배경)" title="곡 설정 (원형 모드·BPM·배경)"', 'aria-label="Song settings (circle mode, BPM, background)" title="Song settings (circle mode, BPM, background)"'),
('aria-label="채보 공유" title="채보 공유"', 'aria-label="Share chart" title="Share chart"'),
('<h2 id="ssh">⚙️ 곡 설정</h2><button id="ssclose" aria-label="곡 설정 닫기">', '<h2 id="ssh">⚙️ Song settings</h2><button id="ssclose" aria-label="Close song settings">'),

('id="decobtn" type="button">🎨 꾸미기</button>', 'id="decobtn" type="button">🎨 Customize</button>'),
('// 곡 옆 ⚙️(BPM·배경 영상)이랑 공유 버튼 팝업', '// popups for the ⚙️ (BPM, background video) and share buttons next to the song name'),
('// 팝업 열려 있을 때 안내 문구(#anal)를 팝업 안에도 보여줌', '// while a popup is open, mirror the status line (#anal) inside it'),
('/* 단계별 화면: 시작 → 곡 선택 → 플레이 설정 (설정은 시작 화면에서) */', '/* staged screens: home → song select → play setup (settings from home) */'),
('/* 시작 화면 */', '/* home screen */'),
('aria-label="시작 화면"', 'aria-label="Home"'),
('aria-label="메인 메뉴"', 'aria-label="Main menu"'),



('data-back aria-label="뒤로">←</button><h2>⚙️ 설정</h2>', 'data-back aria-label="Back">←</button><h2>⚙️ Settings</h2>'),
('aria-label="곡 선택">', 'aria-label="Song select">'),
('data-back aria-label="뒤로">←</button><h2 id="songh">🎵 곡 선택</h2>', 'data-back aria-label="Back">←</button><h2 id="songh">🎵 Song select</h2>'),
('aria-label="플레이 설정">', 'aria-label="Play setup">'),
('data-back aria-label="뒤로">←</button><h2 id="playh">🎚️ 플레이 설정</h2><button class="mini" id="rkbtn">🏆 온라인 랭킹</button>', 'data-back aria-label="Back">←</button><h2 id="playh">🎚️ Play setup</h2><button class="mini" id="rkbtn">🏆 Ranking</button>'),
('<button class="mini" id="dybtn">📅 데일리 챌린지</button><button class="mini" id="pfbtn">👤 프로필·업적</button>', '<button class="mini" id="dybtn">📅 Daily challenge</button><button class="mini" id="pfbtn">👤 Profile & badges</button>'),
(' // (예전 햄버거 메뉴 자리)', ' // (where the old hamburger menu was)'),
('/* 단계별 화면 전환 */', '/* staged screen transitions */'),
(' // 이미 고른 곡 다시 누르면 바로 다음 화면', ' // tapping the already-picked song goes straight to the next screen'),


('<p class="optlbl">⭕ 원형 모드</p>', '<p class="optlbl">⭕ Circle mode</p>'),
('<p class="optlbl">🔄 채보</p>', '<p class="optlbl">🔄 Chart</p>'),

("else $('anal').textContent='채보 직접 만들기는 내가 넣은 곡만 돼. + 곡 추가로 곡을 넣어줘'", "else $('anal').textContent='Making a chart only works on songs you added. Add one with + Add song'"),

('// 솔로 / 멀티 / 채보 만들기 흐름: 같은 곡 선택·플레이 설정 화면을 같이 씀', '// solo / multi / chart-making flows share the song select and play setup screens'),
("$('songh').textContent=m?'⚔️ 대결 곡 선택':ed?'✏️ 채보 만들 곡 선택':'🎵 곡 선택';", "$('songh').textContent=m?'⚔️ Battle song':ed?'✏️ Pick a song to chart':'🎵 Song select';"),
("$('playh').textContent=m?'⚔️ 대결 설정':'🎚️ 플레이 설정';", "$('playh').textContent=m?'⚔️ Battle setup':'🎚️ Play setup';"),
("go.textContent=m?(inRoom?(RB.host?'⚔️ 이 설정으로 대결방 돌아가기':'⚔️ 대결방으로 돌아가기'):'⚔️ 이 설정으로 방 만들기'):'시작';", "go.textContent=m?(inRoom?(RB.host?'⚔️ Back to the room with these settings':'⚔️ Back to the battle room'):'⚔️ Make a room with these settings'):'Start';"),
("$('edmsg').textContent='그 난이도 채보 준비 중'", "$('edmsg').textContent='Getting that difficulty\\'s chart ready'"),
("$('edmsg').textContent='채보 만드는 중이야. 잠깐 있다가 다시 눌러줘'", "$('edmsg').textContent='Still making the chart. Tap again in a moment'"),

('data-i="Lv 숫자가 클수록 어려워. 익스트림까지는 두 손가락으로 칠 수 있고, 마스터부터는 모디파이어가 전부 켜져"', 'data-i="Higher Lv means harder. Up to Extreme you can play with two fingers; from Master on, every modifier is on"'),
('data-i="구글 로그인하면 내 기록이 랭킹에 올라가. 랭킹엔 구글 이름 말고 여기서 정한 닉네임만 보여"', 'data-i="Log in with Google and your records go on the ranking. The ranking shows only the nickname you set here, not your Google name"'),
('data-i="내 최고 기록이나 랭킹 1등의 점수 흐름이랑 같이 달려. 플레이 중 위에 앞서는지 뒤지는지 떠"', 'data-i="Race against your best run or the #1 run. While you play, the top shows whether you\'re ahead or behind"'),
('data-i="노래 틀어놓고 원하는 순간에 버튼 누르면 그 시각이 찍혀. 클라이맥스는 레인 합체가 들어가고 노트가 조금 많아짐. 쉬는 구간은 노트가 확 줄어듦. BPM 바뀜은 그 시각부터 새 BPM. 셔플·메아리·중력 반전을 찍으면 그 종류는 자동 위치 대신 찍은 자리에 나와 (합체는 클라이맥스 자리)"', 'data-i="Play the song and press a button at the moment you want to mark it. Climax brings lane merge and a few more notes. Rest sections have far fewer notes. A BPM change uses the new BPM from that time. Marking shuffle, echo or gravity flip puts that gimmick where you marked it instead of the automatic spot (merge goes on the climax)"'),

('data-i="노트 박자가 노래랑 안 맞으면 절반·두 배로 바꾸거나 직접 고쳐봐"', 'data-i="If the notes don\'t match the beat, try half or double, or edit the BPM yourself"'),
('data-i="노트가 소리보다 늦게 오면 − 쪽으로, 빨리 오면 + 쪽으로 옮겨. 🎯 싱크 맞추기 화면에서 자동으로 맞출 수도 있어"', 'data-i="If notes come later than the sound, move it toward −; if earlier, toward +. The 🎯 sync setup screen can also set it for you"'),
('data-i="눌러서 켜고 끄기. 켤수록 점수 배율이 올라가. 버튼을 꾹 누르면(PC는 마우스 올리면) 각각 설명이 나와"', 'data-i="Tap to turn on or off. More modifiers raise the score multiplier. Hold a button (hover on PC) to see what it does"'),

('data-i="매일 곡이랑 난이도, 모디파이어가 새로 정해지고 그날 하루짜리 랭킹이 돌아가. 몇 번이든 도전할 수 있고 최고 기록만 올라가"', 'data-i="Every day picks a new song, difficulty and modifiers, with a ranking just for that day. Play as often as you like; only your best counts"'),
('data-i="바꾸면 뒤에 보이는 화면에 바로 적용돼. 사진·소리는 이 기기에만 저장돼"', 'data-i="Changes show up on the screen behind right away. Photos and sounds are saved only on this device"'),
('data-i="바꿀 버튼을 누르고 쓸 키를 누르면 돼. 플레이 중엔 Esc로 일시정지"', 'data-i="Tap the button to change, then press the key to use. Esc pauses during play"'),
('data-i="방장이 방을 만들고 코드를 알려주면 친구가 들어와. 방장이 시작을 누르면 다 같이 3초 뒤에 같은 노트로 시작하고, 치는 동안 서로 점수가 실시간으로 보여"', 'data-i="The host makes a room and shares the code, and friends join. When the host starts, everyone begins 3 seconds later with the same notes and sees each other\'s scores live"'),
('data-i="색 있는 업적을 깨면 그 색을 이름 색으로 쓸 수 있어"', 'data-i="Unlock a badge that has a color to use that color for your name"'),
('data-i="업적을 깨면 생겨. 고른 칭호는 랭킹이랑 실시간 대결에서 이름 옆에 보여"', 'data-i="Earned from badges. Your title shows next to your name in rankings and live battles"'),
('data-i="음악이나 영상 파일을 고르면 박자를 분석해서 채보를 자동으로 만들어. 친구가 보낸 곡 파일(.shiftbeat.zip)도 여기로 넣으면 돼. BPM이 중간에 바뀌는 곡도 따라가고, 파일은 이 기기에서만 재생돼. ★ 누르면 목록 위에 고정"', 'data-i="Pick a music or video file and the beat is analyzed to make a chart automatically. Song files from friends (.shiftbeat.zip) go here too. Songs that change BPM midway work, and files play only on this device. Tap ★ to pin a song to the top"'),
('data-i="중력 반전 때는 위아래가 반대로 적용돼"', 'data-i="During gravity flip this applies upside down"'),
('data-i="지금 꾸민 걸 사진까지 통째로 저장해"', 'data-i="Saves your whole current look, photos included"'),
('data-i="첫 줄 시작 = 마디 첫 박(쿵)이 나오는 시각(초). 곡 중간에 빨라지거나 느려지는 곳은 구간을 추가해. ▶ 누르면 그 구간을 딸깍 소리랑 같이 8초 들려줘서 맞는지 확인할 수 있음"', 'data-i="First row start = the time (seconds) of the first downbeat. Add a section where the song speeds up or slows down. ▶ plays that section for 8 seconds with clicks so you can check it"'),
('aria-label="설명" data-i=', 'aria-label="Info" data-i='),
('/* ⓘ 정보 아이콘 */', '/* ⓘ info icons */'),
('/* 난이도 색·아이콘 */', '/* difficulty colors and icons */'),
('// ⓘ 정보 아이콘: 누르면 설명 말풍선', '// ⓘ info icons: tap to show an explanation bubble'),
('// 난이도 색·아이콘 (직접 그린 SVG)', '// difficulty colors and icons (hand-drawn SVG)'),
('<b>솔로 플레이</b></span>', '<b>Solo play</b></span>'),
('<b>멀티 플레이</b></span>', '<b>Multiplayer</b></span>'),
('<b>채보 직접 만들기</b></span>', '<b>Make a chart</b></span>'),
('<b>설정</b></span>', '<b>Settings</b></span>'),
('<label for="off">싱크 <b id="offv">0</b>ms ', '<label for="off">Sync <b id="offv">0</b>ms '),
('>⌨️ PC 키 설정 <button', '>⌨️ PC keys <button'),
('id="mjbtn" type="button">🚪 친구 방에 코드로 들어가기</button>', 'id="mjbtn" type="button">🚪 Join a friend\'s room by code</button>'),
('<p>✏️ 내가 넣은 곡을 골라줘</p>', '<p>✏️ Pick a song you added</p>'),
('<p class="optlbl">난이도 <span id="difnow"></span> <button', '<p class="optlbl">Difficulty <span id="difnow"></span> <button'),
('<p class="optlbl">모디파이어 <button', '<p class="optlbl">Modifiers <button'),
('<span>👻 고스트 <button', '<span>👻 Ghost <button'),



('<p class="optlbl">칭호 <button', '<p class="optlbl">Title <button'),
('<p class="optlbl">이름 색 <button', '<p class="optlbl">Name color <button'),
('<p class="optlbl">🌐 온라인 계정 <button', '<p class="optlbl">🌐 Online account <button'),
('<h2 id="dyh">📅 데일리 챌린지 <button', '<h2 id="dyh">📅 Daily challenge <button'),
('<h2 id="edh">✏️ 채보 에디터 <button', '<h2 id="edh">✏️ Chart editor <button'),
('<h2 id="bth">⚔️ 실시간 대결 <button', '<h2 id="bth">⚔️ Live battle <button'),
('<h2 id="sech">구간 찍기 <button', '<h2 id="sech">Mark sections <button'),
('<h2 id="decoh">꾸미기 <button', '<h2 id="decoh">Customize <button'),
('>저장 슬롯 <button', '>Save slots <button'),
('판정선 높이 <b id="jlv">84</b>% <button', 'Judge line height <b id="jlv">84</b>% <button'),
('<p class="optlbl">방 설정 <small id="rbsetwho"></small></p>', '<p class="optlbl">Room settings <small id="rbsetwho"></small></p>'),
('<button data-v="easy">쉬움</button><button data-v="normal">보통</button><button data-v="mid">어려움</button><button data-v="hard">익스트림</button><button data-v="extreme">마스터</button><button data-v="master">그랜드<wbr>마스터</button>', '<button data-v="easy">Easy</button><button data-v="normal">Normal</button><button data-v="mid">Hard</button><button data-v="hard">Extreme</button><button data-v="extreme">Master</button><button data-v="master">Grand<wbr>master</button>'),
("$('dyinfo').innerHTML=`📅 <b>${ds}</b> 오늘의 챌린지<br>🎵 곡: <b>${escH(c.song.title)}</b><br>🎚️ 난이도: <b>${dTag(c.diff)}</b><br>🧩 모디파이어: <b>${mods.join(', ')||'없음'}</b>${ACH.days.includes(c.key)?'<br>✅ 오늘 도전 완료 · 더 해서 기록 올려봐':''}`", "$('dyinfo').innerHTML=`📅 <b>${ds}</b> Today\\'s challenge<br>🎵 Song: <b>${escH(c.song.title)}</b><br>🎚️ Difficulty: <b>${dTag(c.diff)}</b><br>🧩 Modifiers: <b>${mods.join(', ')||'none'}</b>${ACH.days.includes(c.key)?'<br>✅ Done for today · play again to raise your score':''}`"),
('$(\'edinfo\').textContent=`"${my.name}" · ${DN[my.diff]} 채보 · PC는 ${KEYS.join(\' \')}`', '$(\'edinfo\').textContent=`"${my.name}" · ${DN[my.diff]} chart · PC keys ${KEYS.join(\' \')}`'),
('<div class="seg" id="ghseg"><button data-v="off">끔</button><button data-v="me">내 최고</button><button data-v="top">랭킹 1등</button></div>', '<div class="seg" id="ghseg"><button data-v="off">Off</button><button data-v="me">My best</button><button data-v="top">Rank #1</button></div>'),

('aria-label="데일리 챌린지 닫기"', 'aria-label="Close daily challenge"'),
('aria-label="채보 에디터 닫기"', 'aria-label="Close chart editor"'),
('id="ggbtn" type="button">🌌 등급 안내</button>', 'id="ggbtn" type="button">🌌 Grade guide</button>'),
('id="autobtn" type="button">🤖 오토 시작</button>', 'id="autobtn" type="button">🤖 Auto play</button>'),
('id="prbtn" type="button">🔁 연습 시작</button>', 'id="prbtn" type="button">🔁 Practice</button>'),
('aria-label="연습 설정" title="연습 설정"', 'aria-label="Practice settings" title="Practice settings"'),
('<h2 id="prh">🔁 연습 설정 ', '<h2 id="prh">🔁 Practice settings '),
('data-i="원하는 구간만 골라서 느린 속도로 연습해. 연습한 판은 기록이랑 온라인 랭킹에 안 올라가"', 'data-i="Pick just the part you want and practice it slower. Practice runs don\'t count for records or the online ranking"'),
('aria-label="연습 설정 닫기"', 'aria-label="Close practice settings"'),
('id="prgo" type="button">🔁 이 설정으로 연습 시작</button>', 'id="prgo" type="button">🔁 Practice with these settings</button>'),
('<h2 id="ggh">🌌 등급 안내</h2><button id="ggclose" aria-label="등급 안내 닫기">', '<h2 id="ggh">🌌 Grade guide</h2><button id="ggclose" aria-label="Close grade guide">'),
('<h2 id="rkh">🏆 온라인 랭킹 ', '<h2 id="rkh">🏆 Online ranking '),
(' // 오토·연습은 버튼 누를 때만 그 판에 켜짐', ' // auto and practice are only on for the run their button starts'),
('`Lv ${lvFor(my.diff)} · 노트 ${n}개 · 길이 ${mm(my.buf.duration)}`', '`Lv ${lvFor(my.diff)} · ${n} notes · ${mm(my.buf.duration)} long`'),
('// 버전: GitHub 페이지가 옛날 파일을 캐시해서 보여주면 새 버전으로 자동 새로고침', '// version: if GitHub Pages serves a cached old file, reload into the new version'),
('/* 탭 BPM */', '/* tap BPM */'),
('id="tapopen" type="button">👆 탭해서 BPM 찾기</button>', 'id="tapopen" type="button">👆 Tap to find BPM</button>'),
('<h2 id="taph">👆 탭해서 BPM 찾기 ', '<h2 id="taph">👆 Tap to find BPM '),
('data-i="노래를 틀고 박자(쿵·짝)마다 아래 큰 버튼을 눌러. PC는 아무 키나 눌러도 돼. 마디 첫 박(쿵)에서 시작하면 첫 박 위치도 맞춰져. 8번 넘게 치면 BPM이 나오고, 많이 칠수록 정확해져"', 'data-i="Play the song and tap the big button on every beat. On PC any key works. Start on the first beat of a bar to line up the downbeat too. After 8 taps you get the BPM, and more taps make it more accurate"'),
('aria-label="탭 BPM 닫기"', 'aria-label="Close tap BPM"'),
('id="tpplay" type="button">▶ 노래 틀기</button>', 'id="tpplay" type="button">▶ Play song</button>'),
('<small id="tpn">박자마다 눌러</small>', '<small id="tpn">Tap on every beat</small>'),
('aria-pressed="true">정수로 맞추기</button><button class="mini" id="tpreset" type="button">다시</button>', 'aria-pressed="true">Whole number</button><button class="mini" id="tpreset" type="button">Reset</button>'),
('id="tpcheck" type="button" disabled>🔊 딸깍 소리로 맞는지 듣기</button>', 'id="tpcheck" type="button" disabled>🔊 Check with clicks</button>'),
('id="tpok" type="button" disabled>이 BPM으로 채보 만들기</button>', 'id="tpok" type="button" disabled>Make the chart with this BPM</button>'),
('// 탭으로 BPM 찾기: 노래 들으면서 박자마다 탭 → 직선 맞추기로 BPM·첫 박 위치 계산', '// tap to find BPM: tap each beat while the song plays, then a line fit gives the BPM and downbeat'),
("$('tpplay').textContent='▶ 노래 틀기'", "$('tpplay').textContent='▶ Play song'"),
("$('tpplay').textContent='⏸ 멈추기'", "$('tpplay').textContent='⏸ Stop'"),
("$('tpn').textContent=r?`BPM · 탭 ${n}번`+(r.err>.04?' · 박자가 좀 흔들려':''):n?`${8-n}번 더`:'박자마다 눌러';", "$('tpn').textContent=r?`BPM · ${n} taps`+(r.err>.04?' · taps are a bit uneven':''):n?`${8-n} more`:'Tap on every beat';"),
("$('tpmsg').textContent='먼저 ▶ 노래 틀기를 누르고 박자에 맞춰 쳐줘'", "$('tpmsg').textContent='Tap ▶ Play song first, then tap along to the beat'"),
(' // 2.5초 넘게 쉬면 새로 시작', ' // a gap over 2.5 seconds starts over'),
(' // ×2·÷2: 탭은 그대로 두고 결과만 바꿈', ' // ×2 and ÷2 change only the result, the taps stay'),
("$('tpmsg').textContent='딸깍 소리가 노래 박자랑 맞으면 아래 버튼 눌러. 안 맞으면 다시 쳐봐'", "$('tpmsg').textContent='If the clicks match the beat, tap the button below. If not, tap again'"),
('id="tpseek" min="0" max="1000" value="0" aria-label="곡 위치">', 'id="tpseek" min="0" max="1000" value="0" aria-label="Song position">'),
('data-i="🎵 노트: 노래를 틀어놓고 아래 버튼을 누르면 그 자리에 노트가 찍혀. 꾹 누르면 롱노트. 위 타임라인을 눌러도 노트가 생기고, 있는 노트를 누르면 지워져. 옆으로 끌면 롱노트. 🎬 연출: 판정선 이동·회전, 레인 자리 옮기기, 속도 변화, 기믹, 배경 사진·영상, 글자, 효과를 지금 위치에 넣을 수 있어"', 'data-i="🎵 Notes: play the song and tap the buttons below to place a note there. Hold for a long note. You can also tap the timeline above to add a note, tap a note to remove it, or drag sideways for a long note. 🎬 Effects: move or tilt the judgment line, move lanes, change speed, add gimmicks, background photos or video, text and effects at the current spot"'),
('<button data-v="1">1배</button><button data-v=".75">0.75배</button><button data-v=".5">0.5배</button>', '<button data-v="1">1×</button><button data-v=".75">0.75×</button><button data-v=".5">0.5×</button>'),
('role="tab">🎵 노트</button><button data-v="e" role="tab">🎬 연출</button>', 'role="tab">🎵 Notes</button><button data-v="e" role="tab">🎬 Effects</button>'),
('id="edundo">↩ 되돌리기</button><button class="mini" id="edclear">🗑 노트 전부 지우기</button>', 'id="edundo">↩ Undo</button><button class="mini" id="edclear">🗑 Clear all notes</button>'),
('aria-label="연출 미리보기"', 'aria-label="Effects preview"'),
('<p class="optlbl edat">지금 위치 <b id="edat">0:00.0</b>에 넣기</p>', '<p class="optlbl edat">Add at <b id="edat">0:00.0</b></p>'),
('<button data-k="cam">🎯 판정선</button><button data-k="lane">🎹 레인 자리</button><button data-k="spd">🏎️ 속도</button><button data-k="bg">🖼️ 배경</button><button data-k="txt">💬 글자</button><button data-k="fx">✨ 효과</button><button data-k="shuffle">🔀 셔플</button><button data-k="flip">🙃 중력</button><button data-k="merge">🤝 합체</button><button data-k="echo">🔁 메아리</button>', '<button data-k="cam">🎯 Line</button><button data-k="lane">🎹 Lanes</button><button data-k="spd">🏎️ Speed</button><button data-k="bg">🖼️ Back\xadground</button><button data-k="txt">💬 Text</button><button data-k="fx">✨ Effect</button><button data-k="shuffle">🔀 Shuffle</button><button data-k="flip">🙃 Gravity</button><button data-k="merge">🤝 Merge</button><button data-k="echo">🔁 Echo</button>'),
('<p class="optlbl">넣은 연출 <span id="edevn"></span></p><button class="mini" id="edevclr" type="button">🗑 연출 전부 지우기</button>', '<p class="optlbl">Effects added <span id="edevn"></span></p><button class="mini" id="edevclr" type="button">🗑 Clear all effects</button>'),
('🎮 저장하고 지금 위치부터 해보기', '🎮 Save and test from here'),
("edMsg('영상 넣었어. ＋ 넣기를 누르면 지금 위치부터 영상이 배경으로 나와')", "edMsg('Video added. Tap ＋ Add to show it as the background from here')"),
('<div class="rempty"><b>아직 곡이 없어</b><span>위에 + 곡 추가로 내 노래를 넣거나 🌐 공유 채보 둘러보기에서 받아봐</span></div>', '<div class="rempty"><b>No songs yet</b><span>Add your own with + Add song above, or get one from 🌐 Browse shared charts</span></div>'),
("[['','곡 없음']]", "[['','No songs']]"),
('`${DN[big]} 채보에 넣은 사진이 너무 커서 공유가 안 돼. 에디터에서 사진 몇 장 빼줘`', '`The photos in the ${DN[big]} chart are too big to share. Remove a few in the editor`'),
('오늘은 챌린지 곡이 없어<br>드라이브 노래 링크까지 걸어서 공유된 곡이 생기면 그중에서 골라져', 'no challenge song today<br>Once someone shares a song with a Drive link, the challenge picks from those'),
(' // 지금 위치에서 b박 = 몇 초', ' // b beats from here, in seconds'),
("$('edplay').setAttribute('aria-label','재생')", "$('edplay').setAttribute('aria-label','Play')"),
('id="edplay" type="button" aria-label="재생"', 'id="edplay" type="button" aria-label="Play"'),
("$('edplay').setAttribute('aria-label','멈추기')", "$('edplay').setAttribute('aria-label','Pause')"),
("confirm('저장 안 한 게 있어. 그냥 닫을까?')", "confirm('You have unsaved changes. Close anyway?')"),
("const SFN={pair:'쌍 바꾸기',mirror:'거울',side:'반쪽 바꾸기',random:'랜덤',reset:'원위치'},FXN={flash:'번쩍',shake:'흔들기',zoom:'줌 펀치'};", "const SFN={pair:'swap pairs',mirror:'mirror',side:'swap halves',random:'random',reset:'reset'},FXN={flash:'flash',shake:'shake',zoom:'zoom punch'};"),
('`판정선 ↔${pc(e.x)}', '`Line ↔${pc(e.x)}'),
("return '레인 자리 바꾸기';", "return 'Move lanes';"),
('`속도 ×${e.v}`', '`Speed ×${e.v}`'),
("e.m==='def'?'배경: 기본':e.m==='v'?'배경: 영상'+(e.vs?' (처음부터)':''):'배경: 사진'", "e.m==='def'?'Background: default':e.m==='v'?'Background: video'+(e.vs?' (from start)':''):'Background: photo'"),
('`글자 "${e.s}"`', '`Text "${e.s}"`'),
('`효과: ${FXN[e.k]||e.k}`', '`Effect: ${FXN[e.k]||e.k}`'),
('`셔플: ${SFN[e.kind]||e.kind}`', '`Shuffle: ${SFN[e.kind]||e.kind}`'),
("case 'flip':return '중력 반전';case 'unflip':return '중력 복구';case 'merge':return '레인 합체';case 'split':return '레인 분리';", "case 'flip':return 'Gravity flip';case 'unflip':return 'Gravity back';case 'merge':return 'Lanes merge';case 'split':return 'Lanes split';"),
("case 'echoOn':return '메아리 시작';case 'echoOff':return '메아리 끝';", "case 'echoOn':return 'Echo start';case 'echoOff':return 'Echo end';"),
('const DURS=[[0,\'바로\'],[1,\'1박\'],[2,\'2박\'],[4,\'4박\']],ADDB=\'<button class="mini edadd" data-a="add" type="button">＋ 넣기</button>\';', 'const DURS=[[0,\'Instant\'],[1,\'1 beat\'],[2,\'2 beats\'],[4,\'4 beats\']],ADDB=\'<button class="mini edadd" data-a="add" type="button">＋ Add</button>\';'),
("now='<p>누르면 지금 위치에 바로 들어가</p>'", "now='<p>Tap one to add it here right away</p>'"),
("[['pair','쌍 바꾸기'],['mirror','거울'],['side','반쪽'],['random','랜덤'],['reset','원위치']]", "[['pair','Swap pairs'],['mirror','Mirror'],['side','Halves'],['random','Random'],['reset','Reset']]"),
("[['flip','🙃 중력 반전'],['unflip','원래대로']]", "[['flip','🙃 Gravity flip'],['unflip','Back to normal']]"),
("[['merge','🤝 합체 (2키)'],['split','분리 (4키)']]", "[['merge','🤝 Merge (2 keys)'],['split','Split (4 keys)']]"),
("[['echoOn','🔁 메아리 시작'],['echoOff','메아리 끝']]", "[['echoOn','🔁 Echo start'],['echoOff','Echo end']]"),
("'<p>노트가 내려오는 속도가 바뀌어. 누르면 바로 들어가</p>'", "'<p>Changes how fast notes fall. Tap one to add it right away</p>'"),
("[['flash','⚡ 번쩍'],['shake','📳 흔들기'],['zoom','💥 줌 펀치']]", "[['flash','⚡ Flash'],['shake','📳 Shake'],['zoom','💥 Zoom punch']]"),
("'<p>미리보기를 끌어서 옮기거나 아래로 맞춰</p>'+slH('x','좌우',-.4,.4,.01,f.x,pc)+slH('y','위아래',-.4,.4,.01,f.y,pc)+slH('r','기울기',-180,180,5,f.r,EDFM.r)+slH('z','크기',.5,1.5,.05,f.z,EDFM.z)+'<p>바뀌는 시간</p>'", "'<p>Drag the preview to move it, or use the sliders</p>'+slH('x','Left/right',-.4,.4,.01,f.x,pc)+slH('y','Up/down',-.4,.4,.01,f.y,pc)+slH('r','Tilt',-180,180,5,f.r,EDFM.r)+slH('z','Size',.5,1.5,.05,f.z,EDFM.z)+'<p>Transition time</p>'"),
('data-a="reset" type="button">↺ 원래 자리</button>', 'data-a="reset" type="button">↺ Reset</button>'),
("'<p>미리보기에서 레인 동그라미를 끌어서 원하는 자리에 놔</p>'+segH('pre',[['base','기본'],['wide','넓게'],['narrow','좁게'],['stair','계단'],['v','V자'],['wave','지그재그']],f.pre)+'<p>바뀌는 시간</p>'", "'<p>Drag the lane circles in the preview to where you want them</p>'+segH('pre',[['base','Default'],['wide','Wide'],['narrow','Narrow'],['stair','Stairs'],['v','V shape'],['wave','Zigzag']],f.pre)+'<p>Transition time</p>'"),
('\' class="on"\':\'\'}>기본</button>`', '\' class="on"\':\'\'}>Default</button>`'),
('\' class="on"\':\'\'}>🎬 영상</button>`', '\' class="on"\':\'\'}>🎬 Video</button>`'),
('aria-label="사진"><i data-del="${id}" aria-label="사진 빼기">✕</i>', 'aria-label="Photo"><i data-del="${id}" aria-label="Remove photo">✕</i>'),
('data-a="img">＋ 사진</button>', 'data-a="img">＋ Photo</button>'),
('data-a="vid">＋ 영상</button>', 'data-a="vid">＋ Video</button>'),
("+'<p>바뀌는 시간</p>'+segH('d',[[0,'바로'],[.5,'0.5초'],[1,'1초'],[2,'2초']],f.d)", "+'<p>Transition time</p>'+segH('d',[[0,'Instant'],[.5,'0.5 s'],[1,'1 s'],[2,'2 s']],f.d)"),
(' 영상을 이 시점에 처음부터 틀기</label>', ' Start the video from the beginning here</label>'),
('placeholder="화면에 띄울 글자"', 'placeholder="Text to show on screen"'),
("'<p>크기</p>'+segH('z',[[1,'작게'],[2,'보통'],[3,'크게']],f.z)+'<p>위치</p>'+segH('y',[[.22,'위'],[.45,'가운데'],[.62,'아래']],f.y)+'<p>보이는 시간</p>'+segH('d',[[1,'1박'],[2,'2박'],[4,'4박'],[8,'8박']],f.d)", "'<p>Size</p>'+segH('z',[[1,'Small'],[2,'Medium'],[3,'Large']],f.z)+'<p>Position</p>'+segH('y',[[.22,'Top'],[.45,'Middle'],[.62,'Bottom']],f.y)+'<p>Shown for</p>'+segH('d',[[1,'1 beat'],[2,'2 beats'],[4,'4 beats'],[8,'8 beats']],f.d)"),
('edMsg(`${fmtT(t)}에 넣었어: ${evDesc(e)}`)', 'edMsg(`Added at ${fmtT(t)}: ${evDesc(e)}`)'),
("ED.ev.length?`${ED.ev.length}개`:''", "ED.ev.length?`${ED.ev.length}`:''"),
('aria-label="이 연출 지우기"', 'aria-label="Remove this effect"'),
('\'<p class="edempty">아직 없어. 위에서 골라서 넣어봐</p>\'', '\'<p class="edempty">Nothing yet. Pick one above to add it</p>\''),
('`이 사진을 쓰는 배경 ${n}개도 같이 지워져. 뺄까?`', '`${n} background change(s) using this photo will be removed too. Remove it?`'),
("edMsg('띄울 글자를 먼저 써줘')", "edMsg('Type the text first')"),
("edMsg('지웠어')", "edMsg('Removed')"),
("confirm('넣은 연출을 전부 지울까?')", "confirm('Remove all effects?')"),
("edMsg('사진이 너무 많아서 더 못 넣어. 공유할 때 용량 제한이 있어서, 몇 장 빼줘')", "edMsg('Too many photos to add more. Sharing has a size limit, so remove a few')"),
("edMsg('사진 넣었어. ＋ 넣기를 누르면 지금 위치부터 이 사진이 배경으로 나와')", "edMsg('Photo added. Tap ＋ Add to show it as the background from here')"),
("edMsg('사진을 못 읽었어')", 'edMsg("Couldn\'t read that photo")'),
("edMsg('되돌릴 게 없어')", "edMsg('Nothing to undo')"),
('/* ===== 채보 연출 (에디터에서 직접 넣은 것): 속도·판정선·레인 위치·배경·글자·효과 ===== */', '/* ===== chart effects placed in the editor: speed, judgment line, lane positions, background, text, effects ===== */'),
('// 판정선·레인 위치: 앞 이벤트 값에서 다음 이벤트 값으로 d초 동안 부드럽게', '// judgment line and lane positions: ease from the previous value to the next over d seconds'),
(' // lp: 에디터에서 옮긴 레인 위치 [dx0,dy0,...] (dx는 레인 칸, dy는 화면 높이 비율)', ' // lp: lane positions moved in the editor [dx0,dy0,...] (dx in lane widths, dy as a share of screen height)'),
(' // 속도 변화: 노트 위치 = 그 사이 속도를 다 더한 거리', ' // speed changes: note position = distance summed over the speeds in between'),
('// 배경: 에디터에서 넣은 배경 전환(사진·영상·기본)이 있으면 그 시각부터 바뀜', '// background: switches placed in the editor (photo, video, default) take effect from their time'),
('// 판정선 연출 (이동·회전·확대) + 흔들기·줌 펀치 효과: 판 전체를 캔버스 변환으로 움직임', '// judgment line moves (shift, rotate, zoom) plus shake and zoom punch: the whole field moves with a canvas transform'),
('// 에디터에서 넣은 글자·번쩍 효과', '// text and flash effects placed in the editor'),
(' // 판정선을 돌리거나 옮겼으면 터치 위치도 같이 되돌려서 계산', ' // if the judgment line was moved or rotated, undo that on the touch point too'),
('// 타임라인: 위 띠 = 연출 표시, 아래 4줄 = 레인. 1초 = 폭/6, 지금 위치는 왼쪽 1/3', '// timeline: top strip = effects, 4 rows below = lanes. 1 second = width/6, current spot at the left third'),
('// --- 연출 ---', '// --- effects ---'),
('// 미리보기: 폰 화면(360×640)을 줄여서 그림. 판정선·레인 자리·속도·배경·글자가 지금 위치 기준으로 보임', '// preview: a scaled-down phone screen (360×640) showing the line, lanes, speed, background and text at the current spot'),
('// 미리보기 끌기: 레인 자리 모드면 동그라미 옮기기, 판정선 모드면 판 전체 옮기기', '// preview dragging: in lane mode move the circles, in line mode move the whole field'),
(' // 곡 시작 전(첫 박 앞)이면 0초 뒤 첫 칸으로', ' // before the song starts (ahead of the first beat), snap to the first slot after 0 s'),
('<h2 id="shh">🌐 온라인 공유 ', '<h2 id="shh">🌐 Online sharing '),
('data-i="다른 사람이 올린 채보를 받거나 내 곡을 올려. 🔗 표시가 있으면 노래까지 드라이브에서 한 번에 받아져. 없으면 같은 곡 파일이 내 목록에 있어야 받을 수 있어. 공유된 채보만 온라인 랭킹이 있어"', 'data-i="Get charts other people shared, or upload your own songs. With 🔗 the song comes from Drive in one go. Without it, you need the same song file in your list. Only shared charts have an online ranking"'),
('aria-label="온라인 공유 닫기"', 'aria-label="Close online sharing"'),
('role="tab">🎵 전체</button><button data-v="cust" role="tab">✏️ 커스텀 채보</button><button data-v="up" role="tab">⤴️ 내 곡 올리기</button>', 'role="tab">🎵 All</button><button data-v="cust" role="tab">✏️ Custom charts</button><button data-v="up" role="tab">⤴️ Upload my song</button>'),
('placeholder="곡 이름, 올린 사람, #태그로 찾기" aria-label="공유 채보 검색"', 'placeholder="Search by song, uploader or #tag" aria-label="Search shared charts"'),
('<p class="optlbl">올릴 곡</p>', '<p class="optlbl">Song to upload</p>'),
('aria-label="올릴 곡"></select><label class="filebtn small" for="file">+ 새 곡</label>', 'aria-label="Song to upload"></select><label class="filebtn small" for="file">+ New song</label>'),
('<p class="optlbl">태그 ', '<p class="optlbl">Tags '),
('data-i="쉼표나 띄어쓰기로 나눠서 최대 5개. 다른 사람이 태그로 검색해서 찾을 수 있어. 예: 보컬로이드, 빡셈, 힐링"', 'data-i="Up to 5, separated by commas or spaces. Others can find your chart by searching a tag. For example: vocaloid, hard, chill"'),
('placeholder="예: 보컬로이드 빡셈 힐링" aria-label="태그"', 'placeholder="e.g. vocaloid hard chill" aria-label="Tags"'),
('<p class="optlbl">🔗 구글 드라이브에 노래 ', '<p class="optlbl">🔗 Song on Google Drive '),
('data-i="(선택) 노래도 같이 올리면 받는 사람이 노래까지 한 번에 받아. ☁️ 버튼을 누르면 로그인한 구글 계정 드라이브에 노래를 올리고 링크 공개까지 자동으로 해줘. 이미 올려둔 파일이 있으면 링크를 붙여넣어도 돼"', 'data-i="(Optional) If you upload the song too, others get the song in one go. The ☁️ button uploads it to the Drive of the Google account you signed in with and makes the link public for you. If you already uploaded the file, you can paste its link instead"'),
('☁️ 내 구글 드라이브에 노래 올리기', '☁️ Upload song to my Google Drive'),
('placeholder="또는 드라이브 링크 붙여넣기: https://drive.google.com/file/d/..."', 'placeholder="Or paste a Drive link: https://drive.google.com/file/d/..."'),
('id="sharebtn">🌐 온라인에 채보 공유</button>', 'id="sharebtn">🌐 Share chart online</button>'),
('// 태그: 쉼표·띄어쓰기·#으로 나눔, 최대 5개, 하나에 12글자까지', '// tags: split by commas, spaces or #, at most 5, 12 characters each'),
("'찾는 채보가 없어. 다른 말로 찾아봐'", "'No charts match. Try other words'"),
("'아직 공유된 커스텀 채보가 없어. 채보 에디터로 만든 채보를 공유하면 여기 나와'", "'No custom charts shared yet. Charts made in the chart editor show up here once shared'"),
("'아직 공유된 채보가 없어. ⤴️ 내 곡 올리기에서 첫 채보를 올려봐!'", "'No shared charts yet. Upload the first one in ⤴️ Upload my song!'"),
("[['','곡을 골라줘']]", "[['','Pick a song']]"),
("[['','곡 없음. + 새 곡으로 넣어줘']]", "[['','No songs. Add one with + New song']]"),
("/* 드라이브 자동 업로드: 로그인한 구글 계정에 '이 앱이 만든 파일만' 권한(drive.file)을 받아서 올리고, 링크 있는 사람 누구나 보기로 공개 */", "/* auto Drive upload: get the 'only files this app made' permission (drive.file) on the signed-in Google account, upload, then share with anyone who has the link */"),
("'권한 창이 막혔어. 버튼을 다시 눌러줘'", "'The permission window was blocked. Tap the button again'"),
("'권한 창을 닫았어. 다시 눌러서 허용해줘'", "'The permission window was closed. Tap again and allow it'"),
("'로그인한 구글 계정이랑 같은 계정을 골라줘'", "'Pick the same Google account you signed in with'"),
("'구글 클라우드 프로젝트 shiftbeat-85d77에서 Google Drive API가 꺼져 있어. 켜고 다시 해봐'", "'Google Drive API is turned off in the Google Cloud project shiftbeat-85d77. Turn it on and try again'"),
("'드라이브 권한이 허용 안 됐어. 다시 눌러서 구글 드라이브 권한에 체크해줘'", "'Drive permission was not allowed. Tap again and tick the Google Drive permission'"),
("'권한이 만료됐어. 한 번 더 눌러줘'", "'The permission expired. Tap once more'"),
('`드라이브에 못 올렸어 (${String(c||m).slice(0,40)}). 직접 올리고 링크를 붙여넣어도 돼`', "`Couldn't upload to Drive (${String(c||m).slice(0,40)}). You can upload it yourself and paste the link`"),
("st.textContent='먼저 올릴 곡을 골라줘'", "st.textContent='Pick a song to upload first'"),
("st.textContent='드라이브에 올리려면 첫 화면 오른쪽 위 🔑 로그인으로 구글 로그인해줘'", "st.textContent='To upload to Drive, sign in with Google using 🔑 Sign in at the top right of the home screen'"),
('st.textContent=\'드라이브에 올리기 전에 "공유해도 되는 곡이야"에 체크해줘\'', 'st.textContent=\'Before uploading to Drive, tick "allowed to share it"\''),
("st.textContent='구글 드라이브 권한 확인 중. 뜨는 창에서 허용해줘'", "st.textContent='Checking Google Drive permission. Allow it in the window that opens'"),
('st.textContent=`드라이브에 올리는 중 ${Math.round(p*100)}%`', 'st.textContent=`Uploading to Drive ${Math.round(p*100)}%`'),
("st.textContent='☁️ 드라이브에 올리고 링크 공개까지 했어! 이제 🌐 온라인에 채보 공유를 누르면 노래도 같이 걸려'", "st.textContent='☁️ Uploaded to Drive and made the link public! Now tap 🌐 Share chart online and the song goes with it'"),
# leftovers
('// 저장 공간 아끼려고 줄여서 JPG로 보관 (사진은 이 기기 밖으로 안 나감)', '// downscaled to JPG to save space (photos never leave this device)'),

('BPM 직접 고치기', 'Edit BPM'),
('채보 새로 만들기', 'Rebuild chart'),

]
s = open(SRC, encoding='utf-8').read()
missing = [k for k, v in T if k not in s]
if missing:
    print('NOT FOUND (table out of date):'); [print('  ', m[:120]) for m in missing]; sys.exit(1)
for k, v in sorted(T, key=lambda kv: -len(kv[0])):
    s = s.replace(k, v)
left = [(i + 1, l.strip()[:140]) for i, l in enumerate(s.split('\n')) if re.search('[가-힣]', l.replace('한국어', ''))]
if left:
    print('UNTRANSLATED:'); [print('  ', n, l) for n, l in left]; sys.exit(1)
open(DST, 'w', encoding='utf-8').write(s)
print('wrote', DST, len(s), 'bytes')
# ---- one-file build with a language switch (works inside the artifact viewer too) ----
if len(sys.argv) > 3:
    import json
    src = open(SRC, encoding='utf-8').read()
    b0 = src.index('<body>') + len('<body>'); b1 = src.index('</body>')
    body = src[b0:b1]; si = body.rindex('<script>'); se = body.rindex('</script>')
    ui, code = body[:si], body[si + len('<script>'):se]
    assert '</script' not in ui.lower() and '</script' not in code.lower() and '<!--' not in ui + code
    pairs = json.dumps(sorted(T, key=lambda kv: -len(kv[0])), ensure_ascii=False).replace('<', '\\u003c')
    import os
    lj = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'loader.js'), encoding='utf-8').read()
    loader = '<script data-sb>\n' + lj.replace('__EN__', pairs) + '</script>\n'
    out = (src[:b0] + '\n<script type="text/x-shiftbeat-ui" id="sb-ui" data-sb>' + ui + '</script>\n'
           + '<script type="text/x-shiftbeat-game" id="sb-game" data-sb>' + code + '</script>\n' + loader + src[b1:])
    open(sys.argv[3], 'w', encoding='utf-8').write(out)
    print('wrote', sys.argv[3], len(out), 'bytes')
