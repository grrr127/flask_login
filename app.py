from flask import Flask, request, session, redirect, url_for, render_template, make_response

app = Flask(__name__)
app.secret_key = 'mysecretkeyoz'

@app.route('/')
def index():
    # 쿠키에서 username을 가져옴 (만료됐으면 None)
    cookie_user = request.cookies.get('username')

    # 쿠키가 만료됐으면 → 세션도 강제로 로그아웃 처리
    if 'username' in session and cookie_user is None:
        session.pop('username', None)

    # 세션에서 로그인 정보 확인
    username = session.get('username')

    return render_template('index.html', username=username, cookie_user=cookie_user)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']

        # 세션과 쿠키에 사용자 이름 저장
        session['username'] = username
        resp = make_response(redirect(url_for('index')))
        resp.set_cookie('username', username, max_age=10)  # 쿠키 10초 유지
        return resp

    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    resp = make_response(redirect(url_for('index')))
    resp.set_cookie('username', '', max_age=0)  # 쿠키 삭제
    return resp

if __name__ == '__main__':
    app.run(debug=True)


# from flask import Flask, jsonify, render_template, session ,request, make_response
# from routes.user import user_bp
# from routes.admin import admin_bp

# app = Flask(__name__) # __main__

# @app.route("/") # 사용자로부터 받아온 URL에 해당하는 함수를 매칭해주기 위해서 사용된다.
# def index():
#   return render_template("index.html", name="그리")

# @app.route('/set')
# def set_cookie():
#   #1. "쿠키 설정 완료"라는 내용이 담길 응답(편집)을 먼저 만든다.
#   resp = make_response("쿠키 설정 완료")

#   #2. 그 응답(편집)에 'username'이라는 이름의 쿠키를 붙여서 보낸다.
#   resp.set_cookie('username', 'kim')
#   return resp

# @app.route('/get')
# def get_cookie():
#   #사용자의 요청에 붙어있는 쿠키를 확인한다.
#   username = request.cookies.get('username')
#   return f'꺼내온 쿠키 : {username}'

# if __name__ == '__main__':
#   app.run(debug=True)


# app.register_blueprint(user_bp)
# app.register_blueprint(admin_bp)
# app.secret_key = "qofkdjf93882j1h2j90dds8gv0w" # 보통 직접 작성하지않고 난수 발생시키는 기능을 이용해서 만듬
  
# @app.route('/login')
# def login():
#   session['username'] = 'hong' # key와 value -> dict / username키가 이미 있으면 값이 변경, 없으면 키값을 생성
#   return '로그인 완료 : 세션에 저장됨'

# @app.route('/status')
# def status():
#   username = session.get('username') # 임의 값을 넣는다
#   return f"현재 사용자 : {username}"

# @app.route('/logout')
# def logout():
#   session.pop('username', None) # session.pop를 실행할때 key값이 session.pop에 없으면 에러 발생해서 None을 넣어줌
#   return "로그아웃 완료 : 세션에서 제거됨"

# @app.route('/check')
# def check():
#   # 스크래핑 할 때 후드가 있는지 없는지 확인했던 방법
#   if 'username' in session:
#     return f"{session['username']}님이 로그인 중입니다."
#   return '로그인 해주세요'

# @app.route("/users", strict_slashes=False)
# def users():
#   data = {
#     "title" : "사용자 목록",
#     "users" : [
#       {"name" : "지수", "age" : 30, "skills" : ["Python", "Flask"]},
#       {"name" : "민수", "age" : 22, "skills" : []}      
#     ]
#   }
#   return render_template("users.html", **data) # **data -> 언패킹 
# 리스트 안에 딕트, 딕트안에 리스트 딕트 -> 데이터 타입의 활용


# from flask.json.provider import DefaultJSONProvider # 한글 안깨지게 하는

# app.json = StrJson(app) # 한글 안깨지게 하는

# 한글 안깨지게 하는
# class StrJson(DefaultJSONProvider):
#   def dumps(self, obj, **kwargs):
#     kwargs.setdefault("ensure_ascii", False)
#     return super().dumps(obj, **kwargs)


# /search?query=flask&sort=recent
# @app.route("/search")
# def search():
#   keyword = request.args.get('query') # args => ?query=flask&sort=recent
#   return f"select * from item where lang = keyword"
#   # return f"검색어 : {keyword}" #query는 key라서 값인 flask가 출력됨

# # http://localhost:5000/tags?tag=python&tag=flask&tag=jinja
# @app.route("/tags")
# def tags():
#   keywords = request.args.getlist('tag')
#   return f'태그목록 : {keywords}'

# # http://localhost:5000/shop?keyword=커피머신&category=전자제품
# # 출력 예시 : 검색어 : 커피머신, 카테고리 : 전자제품
# @app.route("/shop")
# def shop():
#   kw = request.args.get('keyword')
#   cg = request.args.get('category')
#   return f'검색어 : {kw}, 카테고리 : {cg}'

# # http://localhost:5000/filter?filter=brand&filter=price&filter=rating
# @app.route('/filter')
# def filter_items():
#   filters = request.args.getlist('filter')
#   return f'적용된 필터 : {filter}'

# @app.route("/hello")
# def hello():
#   return "Hello, student"
# # flask routes 하면 만들어둔 route를 한번에 볼 수 있음

# # /user/출력을 원하는 이름
# @app.route('/user/<username>')
# def show_user_profile(username):
#   return f'안녕하세요, {username}님 !!'

# # 숫자로 받아오게 지정
# @app.route('/post/<int:post_id>')
# def show_post(post_id):
#   return f"포스트 번호 : {post_id}"

# # <str:a>, <int:a>, <float:a>, <path:a>
# #https://127.0.0.1:5000/files/images/profile.jpg # str : 기본값이 -> / 특수기호
# # @app.route('/files/<path:filename>')
# # def show_file(filename):
# #   return f'파일 경로 : {filename}'

# # http://localhost:5000/files/documents/python/lesson1.txt
# @app.route('/files/<path:filename>')
# def show_file(filename):
#   return f'접근한 파일 경로 : {filename}'

# # def 함수이름(인자 : 타입) -> 반환타입 : 
# # @app.route('/hello/<username>') # 기본값 : str
# # def hello(username : str) -> str:
# #   return f'hello, {username}'

# # 정수를 받아 제곱을 계산하는 함수
# @app.route('/square/<int:number>')
# def square(number : int) -> str:
#   result = number ** 2
#   return f'{number} squards is {result}'

# # 문제 1. 나이 계산 API 만들기
# # URL : /birthyear/<int:age>
# # 현재 연도는 2025년으로 가정해서 로직 구현
# # 타입 힌트를 포함하여 birthyear 함수를 만들어주세요
# @app.route('/birthyear/<int:age>')
# def birthyear(age : int) -> str:
#   result = 2025 - age
#   return f'{age}년생의 올해 나이는 {result}살!'

# # 문제 2. 할인 계산 API
# # URL : /discount/<float:price>/<int:rate>
# # 할인율(rate)은 정수 %로 주어짐
# # 최종 가격을 계산하여 문자열로 반환
# @app.route('/discount/<int:price>/<int:rate>')
# def discount(price:int, rate:int) -> str:
#   result = price * (1 - rate * 0.01)
#   return f'할인 가격은 {result}'

# # endpoint 이름 직접 지정
# @app.route('/hello/<name>', endpoint='hello-oz-endpoint')
# def hello_oz(name):
#   return f'hello, {name}'

# with app.test_request_context():
#   result = url_for("hello-oz-endpoint", name='farmer')


# @app.route('/user')
# def get_user():
#   user = {"name":"지수", "age":24}
#   return jsonify(user)

# @app.route('/users', methods=["POST"])
# def create_user():
#   data = {"id":1, "name":"지수"}
#   resp = jsonify(data)
#   resp.status_code = 201 #전세계 공통 상태코드
#   resp.headers["Location"] = f"/user/{data['id']}" # 딕셔너리 데이터 타입에서 해당하는 키를 찾고 그 안에 값을 변경할때
#   return resp


# @app.route('/dict')
# def dict_json():
#   return jsonify({"a": 1})

# @app.route('/list')
# def list_json():
#   return jsonify([1,2,3])

# @app.route("/args")
# def args_json():
#   return jsonify(1, 2, 3) # list 형태로 넘어감

# @app.route("/kwargs")
# def kwargs_json():
#   return jsonify(a=1, b=2) # dict 형태로 넘어감


# @app.route("/error")
# def error_example():
#   error = {"error" : "잘못된 요청입니다."}
#   return jsonify(error), 400

# 의존성때문에 
# if __name__ == '__main__':
#   app.run(debug=True)


# 직렬화가 가능한? python으로 생성한 데이터를 -> 직렬화 -> json(Object<>dict, array<>list, string<>str, number<>int float, boolean<>True False, null<>None)
# datetime -> 2025-12-11 13:20:30 -> type 에러남

# json 지원하지 않는 데이터 타입
# 1. Datetime, date, time, decimal, set, UUID, Path, 커스텀

# 직렬화가 불가한 데이터 타입을 직렬화 시키는 코드
# from datetime import datetime, date, time
# from decimal import Decimal
# from uuid import UUID
# from pathlib import Path

# class StrJson(DefaultJSONProvider):
#   def default(self, obj):
#     if isinstance(obj, (datetime, date, time)):
#       return obj.isoformat()