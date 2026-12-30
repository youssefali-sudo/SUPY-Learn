import sqlite3
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MIGRATIONS=ROOT/"migrations"
class BackendSchemaTests(unittest.TestCase):
 def setUp(self):
  self.db=sqlite3.connect(":memory:")
  self.db.execute("PRAGMA foreign_keys=ON")
  self.db.executescript((MIGRATIONS/"001_initial_schema.sql").read_text())
  self.db.executescript((MIGRATIONS/"002_learning_operations.sql").read_text())
 def tearDown(self): self.db.close()
 def seed(self):
  self.db.execute("INSERT INTO users(id,full_name,email,password_hash,role) VALUES('t','Teacher','t@test.invalid','hash','instructor')")
  self.db.execute("INSERT INTO users(id,full_name,email,password_hash) VALUES('l','Learner','l@test.invalid','hash')")
  self.db.execute("INSERT INTO courses(id,instructor_id,title,slug) VALUES('c','t','SUPY Basics','supy-basics')")
  self.db.execute("INSERT INTO enrollments(id,learner_id,course_id) VALUES('e','l','c')")
 def test_review_requires_enrollment(self):
  self.seed()
  self.db.execute("INSERT INTO course_reviews(id,course_id,learner_id,rating) VALUES('r','c','l',5)")
  with self.assertRaises(sqlite3.IntegrityError):
   self.db.execute("INSERT INTO course_reviews(id,course_id,learner_id,rating) VALUES('x','c','t',4)")
 def test_rating_and_unique_review(self):
  self.seed()
  with self.assertRaises(sqlite3.IntegrityError):
   self.db.execute("INSERT INTO course_reviews(id,course_id,learner_id,rating) VALUES('bad','c','l',9)")
  self.db.execute("INSERT INTO course_reviews(id,course_id,learner_id,rating) VALUES('r','c','l',4)")
  with self.assertRaises(sqlite3.IntegrityError):
   self.db.execute("INSERT INTO course_reviews(id,course_id,learner_id,rating) VALUES('r2','c','l',3)")
 def test_reset_token_hash_unique(self):
  self.seed()
  self.db.execute("INSERT INTO password_reset_tokens(id,user_id,token_hash,expires_at) VALUES('a','l','h','2030-01-01')")
  with self.assertRaises(sqlite3.IntegrityError):
   self.db.execute("INSERT INTO password_reset_tokens(id,user_id,token_hash,expires_at) VALUES('b','l','h','2030-01-01')")
 def test_audit_survives_actor_removal(self):
  self.seed()
  self.db.execute("INSERT INTO users(id,full_name,email,password_hash) VALUES('a','Auditor','a@test.invalid','hash')")
  self.db.execute("INSERT INTO audit_events(id,actor_user_id,action,resource_type) VALUES('a1','a','user.test','user')")
  self.db.execute("DELETE FROM users WHERE id='a'")
  self.assertIsNone(self.db.execute("SELECT actor_user_id FROM audit_events WHERE id='a1'").fetchone()[0])
if __name__=="__main__": unittest.main()
