# 1. 플라스크 도구와 함께 날짜, 수학 도구를 불러옵니다.
from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

# 2. 일할 계산을 위한 도우미 함수
def pro_rata_calc(total_amount, days):
    
    # (기존 방식)
    # daily_rate = total_amount / 30
    # calculated_amount = daily_rate * days
    # return int(calculated_amount) # <- 이 방식이 69999원을 만듭니다.

    # (새로운 방식 - 사용자님 로직)
    # 1. 일일 금액을 먼저 계산합니다 (3333.333...)
    daily_rate_raw = total_amount / 30
    
    # 2. 일일 금액을 '반올림'합니다 (3333원)
    rounded_daily_rate = round(daily_rate_raw)
    
    # 3. '반올림된' 일일 금액에 날짜 수를 곱합니다 (3333 * 21)
    final_amount = rounded_daily_rate * days
    
    # 4. 최종 금액(69993)을 반환합니다.
    return final_amount

# 3. 메인 페이지 로직
@app.route('/', methods=['GET', 'POST'])
def daily_calculator():
    
    # POST: [계산하기] 버튼을 눌렀을 때
    if request.method == 'POST':
        try:
            # 1. HTML 폼에서 날짜 값을 가져옵니다.
            start_date_str = request.form['start_date']
            end_date_str = request.form['end_date']

            # 2. 날짜 값이 비었는지 확인
            if not start_date_str or not end_date_str:
                return render_template('index.html', 
                                       error="시작일과 종료일을 모두 선택해주세요.")
            
            # 3. 문자열 날짜를 실제 날짜 객체로 변환
            d_start = datetime.strptime(start_date_str, '%Y-%m-%d')
            d_end = datetime.strptime(end_date_str, '%Y-%m-%d')
            
            # 4. 종료일이 시작일보다 빠른지 확인 (오류 처리)
            if d_end < d_start:
                return render_template('index.html', 
                                       error="종료일이 시작일보다 빠를 수 없습니다.")
            
            # 5. 총 일수 계산 (시작일 포함 +1)
            num_days = (d_end - d_start).days + 1
            
            # 6. 4가지 케이스 계산
            # pro_rata_calc(총금액, 일수)
            
            # 케이스 1: 49만원
            case1 = pro_rata_calc(490000, num_days)
            
            # 케이스 2: 72만원
            case2 = pro_rata_calc(720000, num_days)
            
            # 케이스 3: 72만원 (62 + 10)
            case3_a = pro_rata_calc(620000, num_days)
            case3_b = pro_rata_calc(100000, num_days)
            case3_total = case3_a + case3_b
            
            # 케이스 4: 49만원 (39 + 10)
            case4_a = pro_rata_calc(390000, num_days)
            case4_b = pro_rata_calc(100000, num_days)
            case4_total = case4_a + case4_b
            
            # 7. 계산 결과를 딕셔너리로 묶어서 HTML로 보냄
            results = {
                'num_days': num_days,
                'start': start_date_str,
                'end': end_date_str,
                
                # f"{...:,}" 는 숫자에 1000단위 콤마(,)를 찍어줍니다.
                'case1': f"{case1:,}",
                
                'case2': f"{case2:,}",
                
                'case3_a': f"{case3_a:,}",
                'case3_b': f"{case3_b:,}",
                'case3_total': f"{case3_total:,}",
                
                'case4_a': f"{case4_a:,}",
                'case4_b': f"{case4_b:,}",
                'case4_total': f"{case4_total:,}",
            }
            
            return render_template('index.html', results=results)

        except Exception as e:
            # 기타 오류 (예: 날짜 형식이 잘못됨)
            return render_template('index.html', 
                                   error=f"계산 중 오류 발생: {e}")

    # GET: 그냥 페이지에 처음 방문했을 때
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)