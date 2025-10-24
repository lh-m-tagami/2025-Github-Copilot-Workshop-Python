"""
ポモドーロタイマー メインルート
"""
from flask import Blueprint, render_template

# メインページのBlueprint
main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    """
    メインページを表示
    
    Returns:
        str: レンダリングされたHTMLテンプレート
    """
    return render_template('index.html')