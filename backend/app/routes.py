import os
from flask import request, jsonify, session, redirect, url_for
from app import app, db
from app.models import News, User
from datetime import datetime

@app.before_first_request
def create_tables():
    db.create_all()

def get_current_user():
    uid = session.get('user_id')
    if not uid:
        return None
    return User.query.get(uid)

@app.route('/api/news', methods=['GET'])
def api_list_news():
    news = News.query.order_by(News.published_at.desc()).all()
    result = []
    for n in news:
        result.append({
            'id': n.id,
            'title': n.title,
            'category': n.category,
            'published_at': n.published_at.isoformat(),
        })
    return jsonify(result)

@app.route('/api/news/<int:news_id>', methods=['GET'])
def api_get_news(news_id):
    n = News.query.get_or_404(news_id)
    return jsonify({
        'id': n.id,
        'title': n.title,
        'text': n.text,
        'category': n.category,
        'published_at': n.published_at.isoformat(),
        'owner_id': n.owner_id,
    })

@app.route('/api/news', methods=['POST'])
def api_create_news():
    user = get_current_user()
    if not user:
        return jsonify({'error': 'authentication required'}), 401
    data = request.json or {}
    title = data.get('title')
    text = data.get('text')
    category = data.get('category')
    if not title or not text or not category:
        return jsonify({'error': 'missing fields'}), 400
    n = News(title=title, text=text, category=category, owner_id=user.id)
    db.session.add(n)
    db.session.commit()
    return jsonify({'id': n.id}), 201

@app.route('/api/news/<int:news_id>', methods=['PUT'])
def api_update_news(news_id):
    user = get_current_user()
    if not user:
        return jsonify({'error': 'authentication required'}), 401
    n = News.query.get_or_404(news_id)
    if n.owner_id != user.id:
        return jsonify({'error': 'forbidden'}), 403
    data = request.json or {}
    n.title = data.get('title', n.title)
    n.text = data.get('text', n.text)
    n.category = data.get('category', n.category)
    db.session.commit()
    return jsonify({'status': 'ok'})

@app.route('/api/news/<int:news_id>', methods=['DELETE'])
def api_delete_news(news_id):
    user = get_current_user()
    if not user:
        return jsonify({'error': 'authentication required'}), 401
    n = News.query.get_or_404(news_id)
    if n.owner_id != user.id:
        return jsonify({'error': 'forbidden'}), 403
    db.session.delete(n)
    db.session.commit()
    return jsonify({'status': 'deleted'})

@app.route('/register', methods=['POST'])
def register():
    data = request.json or {}
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        return jsonify({'error': 'missing fields'}), 400
    if User.query.filter_by(username=username).first():
        return jsonify({'error': 'exists'}), 400
    u = User(username=username)
    u.set_password(password)
    db.session.add(u)
    db.session.commit()
    return jsonify({'status': 'ok'})

@app.route('/login', methods=['POST'])
def login():
    data = request.json or {}
    username = data.get('username')
    password = data.get('password')
    u = User.query.filter_by(username=username).first()
    if u and u.check_password(password):
        session['user_id'] = u.id
        return jsonify({'status': 'ok'})
    return jsonify({'error': 'invalid'}), 401

@app.route('/logout', methods=['POST'])
def logout():
    session.pop('user_id', None)
    return jsonify({'status': 'ok'})
