from flask import render_template, request, redirect, url_for, flash, abort
from app import db
from app.posts import posts_bp
from app.posts.forms import PostForm
from app.posts.models import Post

# 1. ПЕРЕГЛЯД ВСІХ ПОСТІВ (Read)
@posts_bp.route('/')
def get_posts():
    # Отримуємо всі пости, відсортовані за датою (спадання)
    posts = Post.query.order_by(Post.posted.desc()).all()
    return render_template('posts/posts.html', posts=posts)

# 2. ДЕТАЛЬНИЙ ПЕРЕГЛЯД (Read)
@posts_bp.route('/<int:id>')
def detail_post(id):
    post = db.session.get(Post, id)
    if not post:
        abort(404)
    return render_template('posts/detail_post.html', post=post)

# 3. СТВОРЕННЯ ПОСТА (Create)
@posts_bp.route('/create', methods=['GET', 'POST'])
def create_post():
    form = PostForm()
    if form.validate_on_submit():
        new_post = Post(
            title=form.title.data,
            content=form.content.data,
            category=form.category.data,
            is_active=form.is_active.data,
            posted=form.publish_date.data
        )
        db.session.add(new_post)
        db.session.commit()
        flash(f"Post '{new_post.title}' created!", 'success')
        return redirect(url_for('posts.get_posts'))
    
    return render_template('posts/add_post.html', form=form, title="Create Post")

# 4. РЕДАГУВАННЯ (Update) [cite: 477]
@posts_bp.route('/<int:id>/update', methods=['GET', 'POST'])
def update_post(id):
    post = db.session.get(Post, id)
    if not post:
        abort(404)
    
    form = PostForm(obj=post) # Заповнюємо форму даними з БД
    
    # Оскільки імена полів дати трохи різняться (publish_date vs posted), заповнимо вручну, якщо це GET
    if request.method == 'GET':
        form.publish_date.data = post.posted

    if form.validate_on_submit():
        form.populate_obj(post) # Оновлюємо об'єкт даними з форми
        # Ручне оновлення дати, якщо populate_obj не впорався через різницю назв
        post.posted = form.publish_date.data 
        
        db.session.commit()
        flash("Post updated!", 'success')
        return redirect(url_for('posts.detail_post', id=post.id))
        
    return render_template('posts/add_post.html', form=form, title="Edit Post")

# 5. ВИДАЛЕННЯ (Delete) [cite: 528]
@posts_bp.route('/<int:id>/delete', methods=['GET', 'POST'])
def delete_post(id):
    post = db.session.get(Post, id)
    if not post:
        abort(404)
        
    if request.method == 'POST':
        db.session.delete(post)
        db.session.commit()
        flash("Post deleted!", 'success')
        return redirect(url_for('posts.get_posts'))
        
    return render_template('posts/delete_confirm.html', post=post)