export type Quote = { who: string; a: string; b: string; c?: string };
export type Fact = { emoji: string; small: string; big: string; color?: string };

export type Episode = {
  label: string;
  asof: string;
  handle: string;
  photo?: string;
  photoCredit?: string;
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
