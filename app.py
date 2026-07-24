from flask import Flask, request, jsonify, send_file, session
import pymysql

app=Flask(__name__)
app.secret_key="bookstack123"

def get_db():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="sushma11",
        database="library_db",
        cursorclass=pymysql.cursors.DictCursor)

@app.route('/script.js')
def script():
    return send_file('script.js')

@app.route('/style.css')
def style():
    return send_file('style.css')

@app.route('/add', methods=['POST'])
def add_books():
    data = request.get_json()
    book_name = data.get('book_name')
    author = data.get('author')
    category = data.get('category')
    if not book_name:
        return jsonify({"message":"error"}),400
    conn=get_db()
    cursor=conn.cursor()
    cursor.execute(
        "insert into books(book_name, author, category)values(%s,%s,%s)",
        (book_name,author,category)
    )
    conn.commit()
    conn.close()
    return jsonify({"message":"added"})

@app.route('/delete', methods=['POST'])
def delete_book():
    data=request.get_json()
    book_id=data.get('book_id')
    conn=get_db()
    cursor=conn.cursor()
    cursor.execute("delete from books where book_id=%s",(book_id))
    conn.commit()
    conn.close()
    return jsonify({"message": "deleted"})

@app.route('/update', methods=['POST'])
def update_book():
    data=request.get_json()
    book_id=data.get('book_id')
    new_name=data.get('book_name')
    new_author=data.get('author')
    new_category=data.get('category')
    conn=get_db()
    cursor=conn.cursor()
    cursor.execute(
        "update books set book_name =%s, author=%s, category=%s where book_id=%s",
        (new_name,new_author,new_category,book_id)
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "updated"})

@app.route('/books', methods=['GET'])
def get_books():
    try:
        conn=get_db()
        cursor=conn.cursor()
        cursor.execute("select * from books")
        books=cursor.fetchall()
        conn.close()
        return jsonify(books)
    except Exception as e:
        return jsonify({"error":str(e)}),500

@app.route('/login', methods=['POST'])
def login():
    data=request.get_json(force=True)
    username=str(data['username'])
    password=str(data['password'])
    conn=pymysql.connect(
        host="localhost",
        user="root",
        password="sushma11",
        database="library_db",
        cursorclass=pymysql.cursors.DictCursor
    )
    cursor=conn.cursor()
    cursor.execute(
        "select * from users where username=%s and password=%s",
        (username, password)
    )
    user=cursor.fetchone()
    conn.close()
    if user:
        session['username']= user['username']
        session['role']= user['role']
        return jsonify({"role":user['role']})
    return jsonify({"role":None})

@app.route('/')
def home():
    if 'role' not in session or session ['role']!='admin':
        return send_file('login.html')
    return send_file('index.html')

@app.route('/student')
def student():
    if 'role' not in session or session ['role']!='student':
        return send_file('login.html')
    return send_file('student.html')

@app.route('/logout')
def logout():
    session.clear()
    return send_file('login.html')

@app.route('/borrow', methods=['POST'])
def borrow_book():
    data = request.get_json(force=True)
    book_id = data.get('book_id')
    username = session.get('username')
    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="sushma11",
        database="library_db",
        cursorclass=pymysql.cursors.DictCursor)
    cursor=conn.cursor()
    cursor.execute(
        "insert into borrow(book_id, username, borrow_date, status) values (%s, %s, CURDATE(), %s)",
        (book_id, username,"borrowed")
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "borrowed"})

@app.route('/return', methods=['POST'])
def return_book():
    data = request.get_json(force=True)
    book_id = data.get('book_id')
    username = session.get('username')
    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="sushma11",
        database="library_db",
        cursorclass=pymysql.cursors.DictCursor)
    cursor=conn.cursor()
    sql= "update borrow set status = 'returned', return_date = CURDATE() where book_id={} and username='{}'".format(book_id,username)
    cursor.execute(sql)
    conn.commit()
    conn.close()
    return jsonify({"message": "returned"})

@app.route('/myborrow', methods=['GET'])
def my_borrow():
    if 'role' not in session:
        return jsonify([])
    username=session.get('username')
    conn=pymysql.connect(
        host="localhost",
        user="root",
        password="sushma11",
        database="library_db",
        cursorclass=pymysql.cursors.DictCursor)
    cursor=conn.cursor()
    cursor.execute(
        "select book_id from borrow where username=%s and status=%s",
        (username,"borrowed")
    )
    borrowed=cursor.fetchall()
    conn.close()
    borrowed_ids=[b['book_id'] for b in borrowed]
    return jsonify(borrowed_ids)

@app.route('/allborrows', methods=['GET'])
def all_borrows():
        conn=pymysql.connect(
            host="localhost",
            user="root",
            password="sushma11",
            database="library_db",
            cursorclass=pymysql.cursors.DictCursor)
        cursor=conn.cursor()
        sql= "select b.borrow_id, b.username, b.borrow_date, b.status, bk.book_name from borrow b join books bk on b.book_id=bk.book_id"
        cursor.execute(sql)
        borrows=cursor.fetchall()
        conn.close()
        return jsonify(borrows)

@app.route('/register-page')
def register_page():
    return send_file('register.html')

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json(force=True)
    username = str(data['username'])
    password = str(data['password'])
    conn=pymysql.connect(
            host="localhost",
            user="root",
            password="sushma11",
            database="library_db",
            cursorclass=pymysql.cursors.DictCursor)
    cursor=conn.cursor()
    cursor.execute(
        "select * from users where username=%s",
        (username,)
    )
    existing = cursor.fetchone()
    if existing:
        conn.close()
        return jsonify({"message":"exist"})
    cursor.execute(
        "insert into users (username, password, role) values(%s,%s,'student')",
        (username, password)
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "success"})

@app.route('/login-page')
def login_page():
    return send_file('login.html')

@app.route('/dashboard', methods=['GET'])
def dashboard():
    conn=pymysql.connect(
            host="localhost",
            user="root",
            password="sushma11",
            database="library_db",
            cursorclass=pymysql.cursors.DictCursor)
    cursor=conn.cursor()
    cursor.execute("select count(*) as total from books")
    total_books = cursor.fetchone()['total']
    cursor.execute("select count(*) as total from users where role='student'")
    total_students = cursor.fetchone()['total']
    cursor.execute("select count(*) as total from borrow where status='borrowed'")
    total_borrowed = cursor.fetchone()['total']
    conn.close()
    available = total_books - total_borrowed
    return jsonify({
        "total_books": total_books,
        "total_students": total_students,
        "total_borrowed": total_borrowed,
        "available": available
    })

@app.route('/add_review', methods=['POST'])
def add_review():
    data=request.get_json(force=True)
    book_id=data.get('book_id')
    review=data.get('review')
    rating=data.get('rating')
    username=session.get('username')
    print("DEBUG:", book_id, username, review, rating)
    conn=pymysql.connect(
            host="localhost",
            user="root",
            password="sushma11",
            database="library_db",
            cursorclass=pymysql.cursors.DictCursor)
    cursor=conn.cursor()
    cursor.execute("insert into reviews (book_id, username, review, rating) values(%s, %s, %s, %s)",
                   (book_id, username, review, rating))
    print("Rows Affected:", cursor.rowcount)
    conn.commit()
    conn.close()
    return jsonify({"message":"added"})

@app.route('/allreviews', methods=['GET'])
def all_reviews():
    conn=pymysql.connect(
            host="localhost",
            user="root",
            password="sushma11",
            database="library_db",
            cursorclass=pymysql.cursors.DictCursor)
    cursor=conn.cursor()
    cursor.execute("select r.username, r.review, r.rating, b.book_name from reviews r join books b on r.book_id=b.book_id order by r.review_date desc"
                   )
    reviews=cursor.fetchall()
    conn.close()
    return jsonify(reviews)

@app.route('/quote', methods=['GET'])
def get_quote():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("select quote_text, author, book_name from quotes order by id desc limit 1")
    quote = cursor.fetchone()
    conn.close()
    return jsonify(quote if quote else{})

@app.route('/quote', methods=['POST'])
def set_quote():
    if 'role' not in session or session['role'] != 'admin':
        return jsonify({"message":'unauthorized'}),403
    data = request.get_json(force=True)
    quote_text = data.get('quote_text')
    author = data.get('author')
    book_name = data.get('book_name')
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "insert into quotes(quote_text, author, book_name, update_date) values (%s, %s, %s, CURDATE())",
        (quote_text, author, book_name)
    )
    conn.commit()
    conn.close()
    return jsonify({"message":"updated"})
    
        

if __name__== '__main__':
    app.run(debug=True)