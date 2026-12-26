from functools import wraps
from flask import flash, jsonify, redirect, request
from flask_login import current_user
from eapp import login


GOI_MON = ('PHUC_VU',)
BEP = ('DAU_BEP',)
THANH_TOAN = ('THU_NGAN',)
THONG_KE = ('QUAN_LY',)


def has_role(roles):
    return (current_user.is_authenticated
            and current_user.vai_tro.ma_vai_tro in (*roles, 'QUAN_TRI'))


def role_required(roles, api=False):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            if not current_user.is_authenticated:
                if api:
                    return jsonify({'status': 401, 'err_msg': 'Vui lòng đăng nhập!'})
                return login.unauthorized()
            if not has_role(roles):
                msg = 'Bạn không có quyền thực hiện chức năng này!'
                if api:
                    return jsonify({'status': 403, 'err_msg': msg})
                flash(msg, 'danger')
                return redirect('/')
            return f(*args, **kwargs)
        return wrapper
    return decorator
