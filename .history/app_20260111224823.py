from flask import Flask, request, jsonify
import psycopg2
from psycopg2.extras import RealDictCursor
import os
import logging

app = Flask(__name__)

logging.basicConfig(
    filename='/logs/app.log',
    level=logging.INFO,
    format='%(asctime)s - %(message)s'
)


def get_db():
    conn = psycopg2.connect(
        host=os.getenv('DB_HOST', 'postgres-service'),
        database=os.getenv('DB_NAME', 'mydb'),
        user=os.getenv('DB_USER', 'user'),
        password=os.getenv('DB_PASSWORD', 'password'),
        port=os.getenv('DB_PORT', '5432')
    )
    return conn


def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            email VARCHAR(100)
        )
    ''')
    conn.commit()
    cur.close()
    conn.close()


@app.route('/users', methods=['GET'])
def get_users():
    logging.info('GET /users')
    conn = get_db()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute('SELECT * FROM users')
    users = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(users)


@app.route('/users', methods=['POST'])
def create_user():
    data = request.json
    logging.info(f'POST /users - {data}')
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        'INSERT INTO users (name, email) VALUES (%s, %s) RETURNING id',
        (data['name'], data['email'])
    )
    user_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({'id': user_id, 'name': data['name'], 'email': data['email']}), 201


@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    logging.info(f'DELETE /users/{user_id}')
    conn = get_db()
    cur = conn.cursor()
    cur.execute('DELETE FROM users WHERE id = %s', (user_id,))
    conn.commit()
    cur.close()
    conn.close()
    return '', 204


if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)
```

**requirements.txt**:
```
flask
psycopg2-binary
