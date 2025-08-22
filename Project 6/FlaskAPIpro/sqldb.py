import sqlite3


def init_db(db_name):
    conn=sqlite3.connect(db_name)
    cursor= conn.cursor()
    cursor.execute(
        '''
        
'''
    )