from __future__ import annotations
import sqlite3, re, pickle
import pandas as pd, duckdb
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .utils import SQLITE_PATH, DUCKDB_PATH, DATA_DIR, ensure_dirs, now_iso
SCHEMA=["CREATE TABLE IF NOT EXISTS documents(document_id INTEGER PRIMARY KEY,title TEXT,source_type TEXT,body TEXT,created_at TEXT)","CREATE TABLE IF NOT EXISTS chunks(chunk_id INTEGER PRIMARY KEY,document_id INTEGER,chunk_text TEXT,chunk_index INTEGER)","CREATE TABLE IF NOT EXISTS concepts(concept_id INTEGER PRIMARY KEY,concept TEXT,document_id INTEGER,weight REAL)","CREATE TABLE IF NOT EXISTS tags(tag_id INTEGER PRIMARY KEY,document_id INTEGER,tag TEXT)","CREATE TABLE IF NOT EXISTS study_sessions(session_id INTEGER PRIMARY KEY,document_id INTEGER,minutes INTEGER,confidence INTEGER,created_at TEXT)","CREATE TABLE IF NOT EXISTS flashcards(card_id INTEGER PRIMARY KEY,document_id INTEGER,question TEXT,answer TEXT,created_at TEXT)","CREATE TABLE IF NOT EXISTS quiz_attempts(attempt_id INTEGER PRIMARY KEY,card_id INTEGER,user_answer TEXT,is_correct INTEGER,created_at TEXT)"]
SAMPLE=[('DuckDB Analytics','DuckDB is an in-process analytical database. It is excellent for local analytics, columnar scans and SQL over files.'),('RAG Systems','Retrieval augmented generation combines search with language generation. A local fallback can use TF-IDF search.'),('Learning Science','Spaced repetition, active recall and feedback loops improve retention and long term mastery.'),('Machine Learning','Machine learning models learn patterns from examples. Evaluation prevents misleading conclusions.')]
def connect_sqlite(path=SQLITE_PATH):
    ensure_dirs(); con=sqlite3.connect(path,check_same_thread=False); con.row_factory=sqlite3.Row
    for s in SCHEMA: con.execute(s)
    seed(con); con.commit(); return con

def seed(con):
    if con.execute('select count(*) from documents').fetchone()[0]: return
    for title,body in SAMPLE: ingest_text(con,title,body,'seed')

def chunk_text(text, size=320):
    words=text.split(); return [' '.join(words[i:i+size]) for i in range(0,len(words),size)] or [text]

def ingest_text(con,title,body,source_type='manual'):
    cur=con.execute('insert into documents(title,source_type,body,created_at) values(?,?,?,?)',(title,source_type,body,now_iso())); doc_id=cur.lastrowid
    for i,ch in enumerate(chunk_text(body,60)): con.execute('insert into chunks(document_id,chunk_text,chunk_index) values(?,?,?)',(doc_id,ch,i))
    for c in extract_concepts(body)[:8]: con.execute('insert into concepts(concept,document_id,weight) values(?,?,?)',(c,doc_id,1.0))
    con.execute('insert into flashcards(document_id,question,answer,created_at) values(?,?,?,?)',(doc_id,f'What is the key idea of {title}?',body.split('.')[0],now_iso()))
    con.commit(); return doc_id

def extract_concepts(text):
    words=re.findall(r'[A-Za-z]{5,}', text.lower()); stop={'about','there','their','which','local','using','from'}
    return list(dict.fromkeys([w for w in words if w not in stop]))

def build_index(con=None):
    con=con or connect_sqlite(); chunks=pd.read_sql_query('select * from chunks',con); vec=TfidfVectorizer(stop_words='english'); mat=vec.fit_transform(chunks.chunk_text); return chunks,vec,mat

def search(query,k=5):
    chunks,vec,mat=build_index(); sims=cosine_similarity(vec.transform([query]),mat).ravel(); out=chunks.copy(); out['score']=sims; return out.sort_values('score',ascending=False).head(k)

def generate_flashcards(con=None):
    con=con or connect_sqlite(); docs=pd.read_sql_query('select * from documents',con)
    for d in docs.itertuples(index=False):
        con.execute('insert into flashcards(document_id,question,answer,created_at) values(?,?,?,?)',(d.document_id,f'Explain {d.title} in one sentence.',d.body[:180],now_iso()))
    con.commit(); return pd.read_sql_query('select * from flashcards',con)

def build_duckdb():
    con=connect_sqlite(); ensure_dirs(); db=duckdb.connect(str(DUCKDB_PATH))
    for t in ['documents','chunks','concepts','tags','study_sessions','flashcards','quiz_attempts']:
        df=pd.read_sql_query(f'select * from {t}',con); db.execute(f'drop table if exists raw_{t}'); db.register('df',df); db.execute(f'create table raw_{t} as select * from df'); db.unregister('df')
    db.execute('create or replace table mart_document_coverage as select d.document_id,d.title,count(c.chunk_id) chunks,count(f.card_id) flashcards from raw_documents d left join raw_chunks c using(document_id) left join raw_flashcards f using(document_id) group by 1,2')
    db.execute('create or replace table mart_concept_mastery as select concept,count(*) appearances,avg(weight) weight from raw_concepts group by concept')
    db.execute('create or replace table mart_study_progress as select d.title,coalesce(sum(s.minutes),0) as total_minutes,coalesce(avg(s.confidence),0) as confidence from raw_documents d left join raw_study_sessions s using(document_id) group by d.title')
    db.close(); return True

def q(sql):
    if not DUCKDB_PATH.exists(): build_duckdb()
    with duckdb.connect(str(DUCKDB_PATH)) as db: return db.execute(sql).fetchdf()
