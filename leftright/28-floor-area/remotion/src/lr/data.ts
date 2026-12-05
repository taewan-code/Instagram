export type Quote = { who: string; a: string; b: string; c?: string };
export type Fact = { emoji: string; small: string; big: string; color?: string };

export type Cast = { name: string; role: string; side: "blue" | "red" };
export type Episode = {
  cast?: Cast[];
  label: string;
  asof: string;
  handle: string;
  photo?: string;
  photoCredit?: string;
  bg?: { facts?: { src: string; credit?: string }; left?: { src: string; credit?: string }; right?: { src: string; credit?: string } };
  hook: {
    emoji: string;
    line1: string;
    line2: string;
    stamp: string;
    sub: string;
    qBlue: string;
    qRed: string;
  };
  factsTitle: string;
  facts: Fact[];
  left: { title: string; sub: string; quotes: Quote[] };
  right: { title: string; sub: string; quotes: Quote[] };
  clash: { title: string; l: string; r: string; pl: string; pr: string; foot: string };
  cta: string;
};

export const ep19: Episode = {
  cast: [{ name: "이재명", role: "대통령", side: "blue" }, { name: "이기인", role: "개혁신당 비대위원장", side: "red" }],
  label: "좌우통역 #19",
  asof: "2026.12.04 기준",
  handle: "@leftright.translator · 이기인 vs 이 대통령",
  photo: "assembly.jpg",
  photoCredit: "사진: 국회의사당 · frakorea · CC BY 2.0",
  hook: {
    emoji: "🍚",
    line1: "단식 나흘째 악수하며",
    line2: "“탄핵 반대해 주십시오”",
    stamp: "“이런 데서 그런 얘기 하는 거 아니야”",
    sub: "12/3 국민주권의 날 기념식 · 개혁신당 전언",
    qBlue: "예의 없다?",
    qRed: "간절한 호소?",
  },
  factsTitle: "무슨 일이었냐면",
  facts: [
    { emoji: "🍚", small: "개혁신당 이기인 비대위원장", big: "조희대 탄핵 반대 단식 · 오늘 5일째" },
    { emoji: "🤝", small: "12/3 기념식에서 대통령과 악수하며", big: "“대법원장 탄핵에 반대해 주십시오”", color: "#FFD23F" },
    { emoji: "🗣️", small: "이 대통령 답 (개혁신당이 전한 말)", big: "“이런 데서 그런 얘기 하는 거 아니야”", color: "#F06E73" },
    { emoji: "🏛️", small: "민주당", big: "9일 의원총회에 탄핵소추안 보고 예정" },
  ],
  left: {
    title: "진보 쪽은",
    sub: "민주당: 기념식을 정치 무대로 삼았다",
    quotes: [
      { who: "이재명 대통령 · 12/3 (개혁신당 전언)", a: "“이런 데서 그런 얘기", b: "하는 거 아니야”" },
      { who: "민주당 이주희 원내대변인 · 12/3 서면브리핑", a: "“그런 이야기를 할 자리가 아니라는 답을", b: "듣고도 거듭 답변을 재촉했다”" },
      { who: "민주당 이주희 원내대변인 · 12/3", a: "“내란에 맞서 민주주의를 맨몸으로 지켜낸", b: "우리 국민에 대한 예의가 아니다”" },
    ],
  },
  right: {
    title: "보수·개혁신당 쪽은",
    sub: "이기인: 탄핵 막으려 단식 계속",
    quotes: [
      { who: "개혁신당 이기인 비대위원장 · 12/3 무대", a: "“저는 이런 세상을 위해 2년 전", b: "그날 밤 계엄을 막은 게 아니다”" },
      { who: "이기인 · 12/3 기념식 환영사", a: "“자기 사건의 수사와 기소를 들여다볼", b: "특별검사를 직접 임명했다”" },
      { who: "이기인 · 12/3 대통령에게", a: "“대통령님,", b: "대답해 주십시오”" },
    ],
  },
  clash: {
    title: "기념식 악수, 어떻게 봐?",
    l: "예의",
    r: "호소",
    pl: "자리 가려야?",
    pr: "할 말 했다?",
    foot: "민주당은 9일 의총서 탄핵안 보고",
  },
  cta: "친구는 파랑? 빨강? 보내서 물어봐",
};

export const ep09: Episode = {
  cast: [{ name: "민주당·이임성", role: "특검", side: "blue" }, { name: "국민의힘·강백신", role: "검사", side: "red" }],
  label: "좌우통역 #9",
  asof: "2026.12.04 기준",
  handle: "@leftright.translator · 조작기소 특검",
  photo: "supreme_court.jpg",
  photoCredit: "사진: 서초동 대법원 · Seoul Institute · CC BY 4.0",
  hook: {
    emoji: "🔍",
    line1: "조작기소 특검 출범",
    line2: "309명·200일·12개 사건",
    stamp: "“합법을 가장한 국가폭력”",
    sub: "수사 대상 강백신 검사 · 12/3",
    qBlue: "진상규명?",
    qRed: "셀프 특검?",
  },
  factsTitle: "지금 어디까지 왔냐면",
  facts: [
    { emoji: "🧑‍⚖️", small: "11/30 대통령이 민주당 추천 인사 임명", big: "이임성 특검 · 최장 200일" },
    { emoji: "🗂️", small: "수사 대상 12개 사건 중", big: "6개가 이 대통령 관련 사건", color: "#FFD23F" },
    { emoji: "⚖️", small: "12/3 대법원 (쌍방울 김성태)", big: "대북송금 추가 기소는 적법", color: "#F06E73" },
    { emoji: "🏛️", small: "서해 피격 유족이 낸 헌법소원", big: "헌재, 정식 심판에 회부" },
  ],
  left: {
    title: "특검·민주당 쪽은",
    sub: "검찰의 조작 수사, 끝까지 밝혀야",
    quotes: [
      { who: "민주당 한병도 원내대표 · 11/5", a: "“…진술을 회유하고 증거를 왜곡했다면", b: "그 책임을 엄중히 물어야 한다”" },
      { who: "민주당 김성회 원내대변인 · 11/17", a: "“공소 취소 관련 조항뿐 아니라", b: "기존 사건의 이첩 요구권까지", c: "모두 삭제했다”" },
      { who: "이임성 특검 · 12/1 첫 회견", a: "“진상규명까지가", b: "특별검사의 역할”" },
    ],
  },
  right: {
    title: "국민의힘·반대 쪽은",
    sub: "대통령이 자기 사건 특검을 골랐다",
    quotes: [
      { who: "국민의힘 최보윤 수석대변인 · 11/8", a: "“사실상 대통령 한 사람을 위한", b: "특검이라는 비판을 피하기 어렵다”" },
      { who: "국민의힘 정점식 원내대표 · 11/28", a: "“수사를 빙자한", b: "깡패 짓”" },
      { who: "강백신 검사 (수사 대상) · 12/3", a: "“합법을 가장한", b: "국가폭력”" },
    ],
  },
  clash: {
    title: "조작기소 특검, 어떻게 봐?",
    l: "진상규명",
    r: "셀프 특검",
    pl: "조작 밝혀야?",
    pr: "이해충돌?",
    foot: "공소취소 권한은 특검에 없음",
  },
  cta: "친구는 파랑? 빨강? 보내서 물어봐",
};

export const ep14: Episode = {
  cast: [{ name: "진성준", role: "민주당 국방위원장", side: "blue" }, { name: "임종득", role: "국민의힘 국방위 간사", side: "red" }],
  label: "좌우통역 #14",
  asof: "2026.12.04 기준",
  handle: "@leftright.translator · 육·해·공사 통합",
  photo: "kma_parade.jpg",
  photoCredit: "사진: 육군사관학교 졸업식 · 대한민국 국군 · CC BY-SA 2.0",
  hook: {
    emoji: "🎓",
    line1: "육사·해사·공사가 하나로?",
    line2: "2029년 ‘국군사관학교’",
    stamp: "‘졸속통합 결사반대’",
    sub: "국민의힘 국방위원·총동창회 회견 · 11/16",
    qBlue: "미래 합동군?",
    qRed: "졸속 통합?",
  },
  factsTitle: "무엇이 바뀌냐면",
  facts: [
    { emoji: "📜", small: "11/20 진성준 국방위원장 법안 발의", big: "2028년 시행 · 2029학년 첫 입학" },
    { emoji: "🏫", small: "대전 자운대에 통합 본교", big: "1·4학년 함께, 2·3학년 군별", color: "#FFD23F" },
    { emoji: "🧑‍💼", small: "12/2 범정부 추진단 출범", big: "국방부·교육부·국토부 20여 명" },
    { emoji: "📊", small: "반대 측 여론조사 (12/1, 문항 유도성 논란)", big: "‘기존 유지·개선’ 66.6%", color: "#F06E73" },
  ],
  left: {
    title: "진보 쪽은",
    sub: "미래전엔 합동 장교가 필요하다",
    quotes: [
      { who: "민주당 진성준 국방위원장 · 11/20", a: "“급변하는 미래 안보환경에 대응하고", b: "국군 차원의 통합적인", c: "장교양성체계를 구축”" },
      { who: "강신철 국방부 장관 · 11/18", a: "“방향은 명확하고 과감하게,", b: "추진 과정은 면밀하고 신중하게”" },
      { who: "진성준 위원장 측 · 기혼자 입학 허용", a: "“청년들의 선택 폭을", b: "넓히려는 취지”" },
    ],
  },
  right: {
    title: "보수 쪽은",
    sub: "80년 사관학교, 검증 없이 없애나",
    quotes: [
      { who: "국민의힘 임종득 국방위 간사 · 12/1", a: "“생도의 96.8%가 사관학교 통합에", b: "우려의 뜻을 표명했다”" },
      { who: "육·해·공사 총동창회 · 7/8 궐기대회", a: "“국가안보는 결코 정책 실험의", b: "대상이 될 수 없으며”" },
      { who: "육사 총동창회 · 11/23 공개 질의서", a: "“합동성 강화는 기존 사관학교의", b: "교육과정 개편과 합동교육 강화로도", c: "충분히 달성할 수 있다”" },
    ],
  },
  clash: {
    title: "사관학교 통합, 어떻게 봐?",
    l: "합동군",
    r: "졸속",
    pl: "미래전 대비?",
    pr: "80년 전통?",
    foot: "제정법이라 국회 공청회부터",
  },
  cta: "친구는 파랑? 빨강? 보내서 물어봐",
};

export const ep20: Episode = {
  cast: [{ name: "민주당·진보당", role: "", side: "blue" }, { name: "김건희·윤석열", role: "측", side: "red" }],
  label: "좌우통역 #20",
  asof: "2026.12.04 기준",
  handle: "@leftright.translator · 김건희 9년 · 옥중 기도문",
  photo: "supreme_court.jpg",
  photoCredit: "사진: 서초동 대법원 · Seoul Institute · CC BY 4.0",
  hook: {
    emoji: "⚖️",
    line1: "김건희 합계 징역 9년 확정",
    line2: "같은 날, 부부의 옥중 기도문",
    stamp: "“주님을 대적하는 이론과 세력들”",
    sub: "윤석열 옥중 기도문 · 12/3",
    qBlue: "반성 없다?",
    qRed: "억울하다?",
  },
  factsTitle: "무슨 일이었냐면",
  facts: [
    { emoji: "🏛️", small: "12/3 대법원, '매관매직' 상고 기각", big: "징역 5년 확정" },
    { emoji: "➕", small: "앞서 확정된 징역 4년 (도이치·통일교)", big: "합치면 징역 9년", color: "#FFD23F" },
    { emoji: "💎", small: "목걸이·디올백·이우환 그림은 유죄", big: "명품 시계·세한도 일부는 무죄", color: "#F06E73" },
    { emoji: "📜", small: "같은 날 부부 옥중 기도문", big: "기도문에 계엄 언급은 없어" },
  ],
  left: {
    title: "진보 쪽은",
    sub: "반성은커녕 국민 우롱",
    quotes: [
      { who: "민주당 논평 · 12/3", a: "“반성과 사죄는커녕", b: "끝까지 국민을 우롱하고 있다”" },
      { who: "민주당 논평 · 12/3", a: "“돈을 받고 공직을 팔아먹어도", b: "죄가 없다고 우기는 것,", c: "그것이 내란 세력의 본심”" },
      { who: "진보당 노정현 수석대변인 · 12/3", a: "“헌정질서와 공적 시스템을", b: "뿌리째 뒤흔든 중대 범죄에 대한", c: "응당한 결론”" },
    ],
  },
  right: {
    title: "윤석열·김건희 측은",
    sub: "사죄는 하지만, 매관매직은 아니다",
    quotes: [
      { who: "김건희 측 변호인단 · 12/3", a: "“선물을 거절하지 못한 점, 부적절한", b: "처신으로 국민에게 심려를 끼친 부분은", c: "진심으로 사죄드린다”" },
      { who: "채명성 변호사 · 12/3", a: "“김건희 여사께서 공직을 팔거나", b: "청탁을 거래한 일은 결코 없었습니다”" },
      { who: "윤석열 옥중 기도문 · 12/3", a: "“주님을 대적하는 이론과 세력들을", b: "주님의 공의로 다스려 주시옵소서”" },
    ],
  },
  clash: { title: "징역 9년, 어떻게 봐?", l: "국정농단", r: "억울함", pl: "반성 없다?", pr: "매관매직 아냐?", foot: "통일교·관저 특혜 재판은 계속" },
  cta: "친구는 파랑? 빨강? 보내서 물어봐",
};

export const ep21: Episode = {
  cast: [{ name: "민주당", role: "", side: "blue" }, { name: "장동혁", role: "국민의힘 대표", side: "red" }],
  label: "좌우통역 #21",
  asof: "2026.12.04 기준",
  handle: "@leftright.translator · 계엄 2년, 사과 vs 진짜 내란",
  photo: "assembly.jpg",
  photoCredit: "사진: 국회의사당 · frakorea · CC BY 2.0",
  hook: {
    emoji: "⏳",
    line1: "계엄 2년, 국민의힘은",
    line2: "사과했나?",
    stamp: "“진짜 내란을 벌이고 있는 자는 누구인가”",
    sub: "장동혁 국민의힘 대표 · 12/3",
    qBlue: "사과부터?",
    qRed: "진짜 내란?",
  },
  factsTitle: "12월 3일 하루 동안",
  facts: [
    { emoji: "🏛️", small: "첫 '국민주권의 날' 국회 기념식", big: "국민의힘 지도부 불참" },
    { emoji: "🚫", small: "장동혁 대표 (충남 천안 현장 최고위)", big: "별도 계엄 사과 없음", color: "#F06E73" },
    { emoji: "🙇", small: "한동훈 무소속 의원 (국민의힘에서 제명)", big: "“계엄은 큰 잘못이었다”", color: "#FFD23F" },
    { emoji: "⚖️", small: "한동훈, 제명 무효 소송 냄", big: "국민의힘 집안싸움 법정으로" },
  ],
  left: {
    title: "민주당 쪽은",
    sub: "사과 거부는 ‘내란 정당’ 본색",
    quotes: [
      { who: "민주당 이용우 대변인 · 11/8", a: "“불법 비상계엄 사과도 정쟁으로", b: "몰고 가는 국민의힘,", c: "‘내란 정당’의 본색 그대로”" },
      { who: "민주당 논평 · 12/3", a: "“지금도 윤석열과 김건희를 감싸는", b: "국민의힘은 정녕 공당이 맞는가”" },
    ],
  },
  right: {
    title: "보수 안에서도",
    sub: "장동혁 ‘진짜 내란’ vs 한동훈 ‘사과’",
    quotes: [
      { who: "국민의힘 장동혁 대표 · 12/3", a: "“이 대통령과 민주당의 시곗바늘은 아직도", b: "2024년 12월 3일에 머물러 있다”" },
      { who: "무소속 한동훈 의원 · 12/3", a: "“국민이 ‘이제 그만 됐다’고 할 때까지", b: "잘못을 인정하고, 사과드려야 한다”" },
      { who: "무소속 한동훈 의원 · 12/3 (같은 날)", a: "“민주당이 벌이고 있는 이런 짓이야말로", b: "내란이고 친위 쿠데타”" },
    ],
  },
  clash: { title: "계엄 사과, 아직 필요해?", l: "사과", r: "역공", pl: "끝까지 사과?", pr: "진짜 내란은 저쪽?", foot: "한동훈 제명 무효 소송 진행 중" },
  cta: "친구는 파랑? 빨강? 보내서 물어봐",
};

export const ep22: Episode = {
  cast: [{ name: "김민석", role: "민주당 대표", side: "blue" }, { name: "장동혁", role: "국민의힘 대표", side: "red" }],
  label: "좌우통역 #22",
  asof: "2026.12.04 기준",
  handle: "@leftright.translator · 초과세수 K-보너스",
  photo: "assembly.jpg",
  photoCredit: "사진: 국회의사당 · frakorea · CC BY 2.0",
  hook: {
    emoji: "💸",
    line1: "반도체로 더 걷힌 세금,",
    line2: "국민에게 나눠 준다?",
    stamp: "“돈이라도 뿌리고 싶은 모양”",
    sub: "장동혁 국민의힘 대표 · 페이스북",
    qBlue: "국민배당?",
    qRed: "현금 살포?",
  },
  factsTitle: "💰 그래서 얼마?",
  facts: [
    { emoji: "🏭", small: "한은 추산 반도체 초과 부가가치 576조 중", big: "정부 몫 177조 · 가계 41조" },
    { emoji: "🧾", small: "1인당 얼마? 누구에게?", big: "아직 정해진 것 없음 (‘아이디어 차원’)", color: "#FFD23F" },
    { emoji: "📉", small: "제안한 날 나온 리얼미터 조사", big: "민주당 31.8% · 국민의힘 42.6%", color: "#F06E73" },
    { emoji: "🏦", small: "한국은행 11/26", big: "기준금리 연 3.25%로 인상" },
  ],
  left: {
    title: "진보 쪽은",
    sub: "성장의 열매, 국민과 나누자",
    quotes: [
      { who: "민주당 김민석 대표 · 11/30 X", a: "“초과 세수를 국민 배당이나", b: "K-보너스 같은 형식으로 활용하는", c: "방식 등도 검토해볼 때가 됐다”" },
      { who: "민주당 김민석 대표 · 12/1 민주당TV", a: "“초과세수에는 국가의 역할과", b: "국민적 기여가 존재한다”" },
    ],
  },
  right: {
    title: "보수 쪽은",
    sub: "지지율 떨어지니 돈 뿌리기",
    quotes: [
      { who: "국민의힘 장동혁 대표 · 페이스북", a: "“지지율 꼬라박으니", b: "돈이라도 뿌리고 싶은 모양이다”" },
      { who: "국민의힘 논평 · 11/30", a: "“돈 뿌리기로 본인의", b: "정치적 야욕을 채우는 것”" },
    ],
  },
  clash: { title: "초과세수, 어떻게 써?", l: "나눠 주자", r: "빚 갚자", pl: "국민적 기여?", pr: "미래세대 청구서?", foot: "지급 여부·금액 아직 미정" },
  cta: "친구는 파랑? 빨강? 보내서 물어봐",
};

export const ep23: Episode = {
  cast: [{ name: "천준호", role: "민주당 원내운영수석부대표", side: "blue" }, { name: "조희대", role: "대법원장", side: "red" }],
  label: "좌우통역 #23",
  asof: "2026.12.04 기준",
  handle: "@leftright.translator · 탄핵 앞둔 대법원장의 첫마디",
  photo: "supreme_court.jpg",
  photoCredit: "사진: 서초동 대법원 · Seoul Institute · CC BY 4.0",
  hook: {
    emoji: "🏛️",
    line1: "탄핵 앞둔 대법원장,",
    line2: "첫마디는?",
    stamp: "“어떠한 시련 속에서도 흔들림 없이”",
    sub: "조희대 대법원장 · 12/4 전국법원장회의",
    qBlue: "내란 방조?",
    qRed: "사법 독립?",
  },
  factsTitle: "12월 4일 대법원에서",
  facts: [
    { emoji: "🏛️", small: "전국법원장회의 (법원장 등 46명)", big: "탄핵 추진 뒤 첫 공식 발언" },
    { emoji: "🤐", small: "인사말에 ‘탄핵’·‘국회’ 단어는", big: "한 번도 안 나옴", color: "#FFD23F" },
    { emoji: "🧑‍⚖️", small: "앞서 11/30 전국법관대표회의", big: "110명 중 91명 ‘부당한 탄핵 반대’" },
    { emoji: "🗂️", small: "민주당, 12/9 의원총회에", big: "탄핵소추안 보고 예정", color: "#F06E73" },
  ],
  left: {
    title: "민주당 쪽은",
    sub: "내란엔 침묵, 탄핵엔 반발",
    quotes: [
      { who: "민주당 천준호 원내운영수석부대표", a: "“12.3 내란에 침묵하며 방조하더니", b: "이제는 나서서 내란을", c: "선동하고 돕는 형국”" },
      { who: "민주당 김민석 대표 · 12/3", a: "“내란이 일어났을 때", b: "대법원장은 어떻게 했어야 했는가”" },
      { who: "민주당 이용우 대변인 · 12/4", a: "“탄핵 재판에 대해서도", b: "신중하게 지켜봤으면 좋겠다”" },
    ],
  },
  right: {
    title: "법원·보수 쪽은",
    sub: "정치가 사법부를 흔든다",
    quotes: [
      { who: "조희대 대법원장 · 12/4", a: "“최후의 보루인 법원이", b: "중심을 잃는다면", c: "법치주의의 토대가 흔들리고…”" },
      { who: "국민의힘 임이자 정책위의장 · 12/1", a: "“110명 중 91명, 오죽하면", b: "침묵하던 판사들까지", c: "반대하고 나섰겠느냐”" },
      { who: "국민의힘 정점식 원내대표 · 12/1", a: "“대한민국 법관들이", b: "작지만 큰 용기를 냈습니다”" },
    ],
  },
  clash: { title: "대법원장 탄핵, 어떻게 봐?", l: "내란 책임", r: "사법 독립", pl: "침묵이 방조?", pr: "탄핵이 보복?", foot: "탄핵안 발의 시점은 아직 미정" },
  cta: "친구는 파랑? 빨강? 보내서 물어봐",
};

export const ep24: Episode = {
  cast: [{ name: "이용우", role: "민주당 대변인", side: "blue" }, { name: "윤석열", role: "전 대통령 측", side: "red" }],
  label: "좌우통역 #24",
  asof: "2026.12.04 기준",
  handle: "@leftright.translator · 평양 무인기 2심 30년→23년",
  photo: "supreme_court.jpg",
  photoCredit: "사진: 서초동 대법원 · Seoul Institute · CC BY 4.0",
  hook: {
    emoji: "🛸",
    line1: "평양 무인기 윤석열 2심",
    line2: "30년 → 23년",
    stamp: "“죄질이 불량하고 비난 가능성이 크다”",
    sub: "서울고법 형사1부 · 12/4",
    qBlue: "왜 깎아줘?",
    qRed: "정당한 작전?",
  },
  factsTitle: "12월 4일 서울고법 2심",
  facts: [
    { emoji: "⚖️", small: "윤석열·김용현 (특검 구형 30년)", big: "징역 30년 → 23년" },
    { emoji: "✅", small: "전직 대통령 첫 ‘일반이적’ 유죄", big: "2심도 유죄 유지", color: "#FFD23F" },
    { emoji: "✂️", small: "감형 이유: 무력 충돌은 안 일어남", big: "‘위험’만으론 이익 침해 아냐" },
    { emoji: "🏛️", small: "여인형 10년 · 김용대 집행유예", big: "확정 아님, 대법원 남음", color: "#F06E73" },
  ],
  left: {
    title: "민주당·특검 쪽은",
    sub: "이적죄인데 왜 7년이나 깎나",
    quotes: [
      { who: "민주당 이용우 대변인 · 12/4", a: "“정치적 목적을 위해 국민과", b: "장병들의 목숨까지 내건", c: "천인공노할 범죄”" },
      { who: "민주당 이용우 대변인 · 12/4", a: "“실제 무력 충돌이 일어나지 않은 것은", b: "천만다행이지 윤석열의 공이 아니다”" },
      { who: "내란 특검 · 2심 결심", a: "“그 죄질이 내란보다", b: "오히려 더 무겁다”" },
    ],
  },
  right: {
    title: "윤석열 측은",
    sub: "북한 도발에 맞선 정당한 작전",
    quotes: [
      { who: "윤석열 측 · 2심 결심", a: "“해당 작전은 북한의 도발에 대응한", b: "정당한 안보 조치였으며", c: "비상계엄 명분 조성과는 무관하다”" },
      { who: "윤석열 측 변호인 · 2심 결심", a: "“1심은 추측과 상상으로 판시했는데", b: "법리, 증거, 상식에 따라…”" },
      { who: "윤석열 최후진술 · 2심 결심", a: "“거대 야당이 국정을 마비시키고", b: "헌정질서를 흔들어서", c: "망국의 위기 상황이 됐다고 판단해…”" },
    ],
  },
  clash: { title: "징역 23년, 어떻게 봐?", l: "더 무겁게", r: "무죄다", pl: "왜 깎아줘?", pr: "정당한 작전?", foot: "확정 아님 · 대법원 판단 남음" },
  cta: "친구는 파랑? 빨강? 보내서 물어봐",
};

export const ep25: Episode = {
  cast: [{ name: "조계원", role: "민주당 대변인", side: "blue" }, { name: "정점식", role: "국민의힘 원내대표", side: "red" }],
  label: "좌우통역 #25",
  asof: "2026.12.05 기준",
  handle: "@leftright.translator · 한준호 후보자 학력 논란",
  photo: "assembly.jpg",
  photoCredit: "사진: 국회의사당 · frakorea · CC BY 2.0",
  hook: {
    emoji: "🎓",
    line1: "행안부 장관 후보자 한준호",
    line2: "IQ 154? 163?",
    stamp: "“멘사냥이, 여의도 전청조냐”",
    sub: "국민의힘 박충권 수석대변인 · 페이스북",
    qBlue: "단순 실수?",
    qRed: "사퇴감?",
  },
  factsTitle: "무슨 논란이냐면",
  facts: [
    { emoji: "🏛️", small: "11/23 지명 · 민주당 재선 의원", big: "행안부 장관 후보자 한준호" },
    { emoji: "🎓", small: "인사청문요청안 학력란", big: "원광보건대 졸업 빠짐", color: "#FFD23F" },
    { emoji: "🧠", small: "본인 154 · 2007년 방송 자막 163", big: "IQ·멘사 가입 시점 논란" },
    { emoji: "📝", small: "준비단: 최종학력만 쓰는 줄 알았다", big: "누락 의도 없었다고 해명", color: "#F06E73" },
  ],
  left: {
    title: "민주당은",
    sub: "고쳤고 해명했다, 부풀린 건 없다",
    quotes: [
      { who: "민주당 조계원 대변인", a: "“한 후보자는 없던 것을 만들거나", b: "부풀린 학위는 없다”" },
      { who: "민주당 전은수 원내대변인", a: "“잘못을 인정하고, 정정하고,", b: "근거를 갖춰 해명했다”" },
      { who: "한준호 인사청문회 준비단 · 12/3", a: "“원광보건대 졸업증명서를 누락하려는", b: "의도가 있는 것은 아니며…”" },
    ],
  },
  right: {
    title: "국민의힘은",
    sub: "학력·이력 부풀리기, 물러나라",
    quotes: [
      { who: "국민의힘 정점식 원내대표 · 12/4", a: "“‘스펙냥이’ 한 후보자는", b: "즉각 사퇴하라”" },
      { who: "국민의힘 박충권 수석대변인 · 페이스북", a: "“‘공소취소 라인업’ 마지막 퍼즐이", b: "알고 보니 멘사냥이,", c: "여의도 전청조냐”" },
    ],
  },
  clash: {
    title: "학력 누락, 어떻게 봐?",
    l: "실수",
    r: "부풀리기",
    pl: "정정했으면 됐다?",
    pr: "사퇴해야?",
    foot: "11·23 개각 인사청문회 앞둠",
  },
  cta: "친구는 파랑? 빨강? 보내서 물어봐",
};

export const ep26: Episode = {
  cast: [{ name: "이용우", role: "민주당 대변인", side: "blue" }, { name: "장동혁", role: "국민의힘 대표", side: "red" }],
  label: "좌우통역 #26",
  asof: "2026.12.06 기준",
  handle: "@leftright.translator · 강금실 국정원장 후보자 논란",
  photo: "assembly.jpg",
  photoCredit: "사진: 국회의사당 · frakorea · CC BY 2.0",
  bg: {
    facts: { src: "assembly_road.jpg", credit: "사진: 국회 가는 길 · Alain Seguin · CC BY-SA 3.0" },
    left: { src: "assembly.jpg", credit: "사진: 국회의사당 · frakorea · CC BY 2.0" },
    right: { src: "assembly_road.jpg", credit: "사진: 국회 가는 길 · Alain Seguin · CC BY-SA 3.0" },
  },
  hook: {
    emoji: "🕵️",
    line1: "국정원장 후보자 강금실",
    line2: "친중·반미?",
    stamp: "“친북 국정원장이 가니 친중 국정원장이 왔습니다”",
    sub: "국민의힘 장동혁 대표",
    qBlue: "색깔론?",
    qRed: "안보 우려?",
  },
  factsTitle: "무슨 논란이냐면",
  facts: [
    { emoji: "🏛️", small: "11/23 지명 · 여성 첫 법무부 장관 출신", big: "국정원장 후보자 강금실" },
    { emoji: "🤝", small: "2013~2014년 중국 지방정부 고문", big: "치치하얼시·연변주 고문", color: "#FFD23F" },
    { emoji: "🚀", small: "2016년 입장", big: "사드 배치 반대" },
    { emoji: "📜", small: "국가보안법", big: "대체 입법 필요 주장", color: "#F06E73" },
  ],
  left: {
    title: "민주당은",
    sub: "검증된 인사에 낡은 색깔론",
    quotes: [
      { who: "민주당 이용우 대변인 · 11/25", a: "“이미 여러 공직을 통해 검증된 인사에게", b: "종북 딱지를 붙이는 것은", c: "낡은 색깔론에 불과하다”" },
      { who: "민주당 박선원 최고위원", a: "“…중국에 대해서 이미 잘 알고 파악하고", b: "계신다고 하는 것은", c: "정보기관 수장으로서의 강점…”" },
      { who: "민주당 이용우 대변인 · 11/25", a: "“강 후보자에 대한", b: "모욕이 가관”" },
    ],
  },
  right: {
    title: "국민의힘은",
    sub: "친중·반미 인사, 지명 철회하라",
    quotes: [
      { who: "국민의힘 장동혁 대표", a: "“친북 국정원장이 가니", b: "친중 국정원장이 왔습니다.", c: "공통점은 반미입니다.”" },
      { who: "국민의힘 박충권 수석대변인 · 11/25", a: "“알면서도 강금실 후보자를 지명했다면", b: "그것은 미국에 대한 도발 격 아닐까요?”" },
      { who: "국민의힘 조용술 대변인 · 12/5", a: "“…국가보안법 폐지 주장까지", b: "국가관 논란이 끊이지 않고 있다”" },
    ],
  },
  clash: {
    title: "강금실 국정원장, 어떻게 봐?",
    l: "색깔론",
    r: "안보 우려",
    pl: "검증된 인사?",
    pr: "친중·반미?",
    foot: "11·23 개각 청문회 10일부터",
  },
  cta: "친구는 파랑? 빨강? 보내서 물어봐",
};

export const ep27: Episode = {
  cast: [{ name: "홍익표", role: "후보자 측", side: "blue" }, { name: "조용술", role: "국민의힘 대변인", side: "red" }],
  label: "좌우통역 #27",
  asof: "2026.12.06 기준",
  handle: "@leftright.translator · 홍익표 통일부 장관 후보자 주식 논란",
  photo: "assembly_road.jpg",
  photoCredit: "사진: 국회 가는 길 · Alain Seguin · CC BY-SA 3.0",
  bg: {
    facts: { src: "assembly.jpg", credit: "사진: 국회의사당 · frakorea · CC BY 2.0" },
    left: { src: "assembly_road.jpg", credit: "사진: 국회 가는 길 · Alain Seguin · CC BY-SA 3.0" },
    right: { src: "assembly.jpg", credit: "사진: 국회의사당 · frakorea · CC BY 2.0" },
  },
  hook: {
    emoji: "📈",
    line1: "통일부 장관 후보자 홍익표",
    line2: "배우자 주식 1억2600만원",
    stamp: "“통일부가 아니라 통일주식부가 될 판”",
    sub: "국민의힘 조용술 대변인 · 11/30",
    qBlue: "뒤늦게 안 실수?",
    qRed: "이중잣대?",
  },
  factsTitle: "무슨 논란이냐면",
  facts: [
    { emoji: "🏛️", small: "11/23 지명 · 전 청와대 정무수석", big: "통일부 장관 후보자 홍익표" },
    { emoji: "📈", small: "정무수석 재직 중 5월, 배우자", big: "상장주식 9종목 1억2600만원", color: "#FFD23F" },
    { emoji: "📝", small: "3천만원 넘으면 받아야 하는", big: "직무관련성 심사 안 받음" },
    { emoji: "🏠", small: "행당동 집엔 세입자, 가족은", big: "방배동 아파트 전세살이", color: "#F06E73" },
  ],
  left: {
    title: "후보자·청와대 쪽은",
    sub: "뒤늦게 알았다, 이해충돌 없다",
    quotes: [
      { who: "홍익표 후보자 측", a: "“…직무 관련성 심사 등", b: "관련 절차를 이행하지 못했다”" },
      { who: "홍익표 후보자 측 (SBS)", a: "“배우자의 비상장 주식이 직무 관련성이 없다고 판단돼", b: "법원의 최종 판단을 구하고자", c: "소송을 냈던 것”" },
      { who: "이재명 대통령 · 인사청문 요청사유서", a: "“…북한·통일 분야의 전문성,", b: "정책실무 및 국정운영 경험을", c: "겸비한 인물”" },
    ],
  },
  right: {
    title: "국민의힘은",
    sub: "주식도 집도 내로남불",
    quotes: [
      { who: "국민의힘 조용술 대변인 · 11/30", a: "“이러다 대한민국 통일부가 아니라", b: "통일주식부가 될 판”" },
      { who: "국민의힘 논평 · 11/28", a: "“남에게는 엄격한 잣대를, 자신에게는", b: "'연좌제 금지'까지 운운하는", c: "'내로남불'이자 공직 윤리의 이중 잣대”" },
      { who: "국민의힘 김대식 외통위 간사", a: "“본인 소유 아파트에는 세입자를 두고,", b: "자신은 다른 집에 전세로 살고 있다”" },
    ],
  },
  clash: {
    title: "홍익표 주식, 어떻게 봐?",
    l: "실수",
    r: "이중잣대",
    pl: "뒤늦게 알았다?",
    pr: "통일주식부?",
    foot: "11·23 개각 청문회 10일부터",
  },
  cta: "친구는 파랑? 빨강? 보내서 물어봐",
};

export const ep28: Episode = {
  cast: [{ name: "민주당", role: "1.2배·소형", side: "blue" }, { name: "임이자", role: "국민의힘 정책위의장", side: "red" }],
  label: "좌우통역 #28",
  asof: "2026.12.06 기준",
  handle: "@leftright.translator · 재개발 용적률 1.2배 vs 1.3배",
  photo: "assembly_road.jpg",
  photoCredit: "사진: 국회 가는 길 · Alain Seguin · CC BY-SA 3.0",
  bg: {
    facts: { src: "sejong.jpg", credit: "사진: 정부세종청사 · *Youngjin · CC BY-SA 3.0" },
    left: { src: "assembly.jpg", credit: "사진: 국회의사당 · frakorea · CC BY 2.0" },
    right: { src: "assembly_road.jpg", credit: "사진: 국회 가는 길 · Alain Seguin · CC BY-SA 3.0" },
  },
  hook: {
    emoji: "🏗️",
    line1: "재개발 용적률 올려준다",
    line2: "1.2배? 1.3배?",
    stamp: "“1.3배 수준에는 미치지 못한다”",
    sub: "국민의힘 임이자 정책위의장 · 10/30",
    qBlue: "작은 집 많이?",
    qRed: "국평도 같이?",
  },
  factsTitle: "주택공급 3법, 뭐가 갈리냐면",
  facts: [
    { emoji: "🏗️", small: "도시정비법 · 공공 재개발", big: "용적률 법적 상한의 1.3배" },
    { emoji: "🏘️", small: "민간 재개발·재건축", big: "민주 1.2배 vs 국힘 1.3배", color: "#FFD23F" },
    { emoji: "📐", small: "늘어난 물량은", big: "민주 60㎡ 이하 vs 국힘 절반은 84㎡" },
    { emoji: "⏱️", small: "11/19 본회의에서 빠짐", big: "12월 임시국회서 다시 추진", color: "#F06E73" },
  ],
  left: {
    title: "민주당은",
    sub: "작은 집 많이 = 청년·서민 먼저",
    quotes: [
      { who: "민주당 관계자 (서울경제)", a: "“같은 사업장에서도 더 많은 물량을 공급할 수 있고", b: "분양가도 상대적으로 낮아 청년·서민 등", c: "무주택 실수요자의 주거 부담을 덜 수 있다”" },
      { who: "민주당 한병도 원내대표 · 12/4", a: "“민주당은 정기국회가 마무리되는 대로", b: "바로 12월 임시회를 소집해", c: "민생입법 처리에 박차를…”" },
    ],
  },
  right: {
    title: "국민의힘은",
    sub: "민간도 1.3배, 국평도 짓게",
    quotes: [
      { who: "국민의힘 임이자 정책위의장 · 10/30", a: "“국민의힘이 지속적으로 요구해 온", b: "법적 상한의 1.3배 수준에는", c: "미치지 못한다”" },
      { who: "국민의힘 임이자 정책위의장 · 10/30", a: "“…규제 완화의 물꼬를", b: "민간 영역까지 확대한 점은", c: "다행스럽게 생각한다”" },
    ],
  },
  clash: {
    title: "재개발 용적률, 어떻게 봐?",
    l: "소형 많이",
    r: "국평도",
    pl: "1.2배·60㎡?",
    pr: "1.3배·84㎡?",
    foot: "12월 임시국회 처리 추진",
  },
  cta: "친구는 파랑? 빨강? 보내서 물어봐",
};
