import sqlite3
from flask import Flask , render_template, redirect,request,url_for,flash
from datetime import datetime


app=Flask(__name__)
app.secret_key='sasf asfsdf fsfewrsd f'

@app.route('/')
def home():
    return render_template('index.html')

def get_db_connection():
    conn=sqlite3.connect('blog.db')
    conn.row_factory = sqlite3.Row
    return conn
    

def create_table():
    conn= get_db_connection()
    cursor= conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS posts(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    date_created TEXT)
    ''')
    conn.commit()
    conn.close()

@app.route('/add-post',methods=['GET','POST'])
def add_post():
    if request.method=='POST':
        title=request.form['title']
        content=request.form['content']
        conn= get_db_connection()
        cursor= conn.cursor()
        date_created=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute(''' INSERT INTO posts(title,content,date_created) VALUES (?,?,?)
                        ''',(title,content,date_created))
        conn.commit()
        conn.close()
        flash('Post is added Successfully','success')
        return redirect(url_for('home'))
    
    return render_template('add_post.html')

@app.route('/get-all-posts')
def get_all_posts():
    conn= get_db_connection()
    cursor= conn.cursor()
    cursor.execute('SELECT * FROM posts')
    rows=cursor.fetchall()
    if rows:
        print('    ALL POSTS    \n')
        for row in rows:
            print(f'id: {row[0]} title: {row[1]} content: {row[2]} date_created: row{[3]}')
        else:
            print('No record found ')
    conn.commit()
    conn.close()
    return render_template('posts.html',posts=rows)

def get_post(title):
    title=input('Enter the title of post that you want to get' )
    conn= get_db_connection()
    cursor= conn.cursor()
    cursor.execute('SELECT * FROM posts WHERE title=?',(title, ))
    rows=cursor.fetchone()
    if rows:
        for row in rows:
            print(row)
    else:
        print('No record found ')
    conn.commit()
    conn.close()

@app.route('/delete-post/<int:post_id>',methods=['POST'])
def delete_post(post_id):
        conn=get_db_connection()
        cursor=conn.cursor()
        #cursor.execute('SELECT id FROM posts WHRER title= ?',(id, ))
        cursor.execute('DELETE FROM posts WHERE id=?',(post_id, ))
        conn.commit()
        conn.close()
        flash('Post Deleted succesfully','danger')
        return redirect(url_for('get_all_posts'))
    

@app.route('/update-post/<int:post_id>',methods=['GET','POST'])
def update_post(post_id):
    
    conn= get_db_connection()
    cursor= conn.cursor()
    if request.method=='POST':
        new_title=request.form['title']
        new_content=request.form['content']
        cursor.execute('SELECT * FROM posts where id=?',(post_id, ))
        rows=cursor.fetchone()  
    #if request.method=='POST':
        cursor.execute('UPDATE posts SET title=?, content=? WHERE id=?',(new_title,new_content,post_id))
        conn.commit()
        conn.close()
        flash('Post Updated Successfully','success')
        return redirect(url_for('get_all_posts'))
        
    conn.close()
    return render_template('update_post.html',post='rows')



if __name__ == '__main__':
    create_table()
    app.run(debug=True)