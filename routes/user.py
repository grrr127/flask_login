from flask import Blueprint, render_template

# Blueprint 객체 생성
# 'user'는 Blueprint 이름 지정, __name__은 현재 파일 이름이 자동으로, url_prefix는 접두사
user_bp = Blueprint('user', __name__, url_prefix='/user')

# 라우터 정의
@user_bp.route('/<username>')
def profile(username):
  return render_template('user.html', username=username)