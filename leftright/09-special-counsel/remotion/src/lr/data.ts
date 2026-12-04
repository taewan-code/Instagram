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
