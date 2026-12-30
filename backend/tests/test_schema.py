import sqlite3
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIGRATIONS = ROOT / "migrations"

class BackendSchemaTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.db.execute("PRAGMA foreign_keys=ON")
        for migration in sorted(MIGRATIONS.glob("*.sql")):
            self.db.executescript(migration.read_text())

    def tearDown(self):
        self.db.close()

    def seed(self, visibility="published", enrollment_status="active"):
        self.db.execute("INSERT INTO users(id,full_name,email,password_hash,role) VALUES('teacher','Teacher','t@test.invalid','hash','instructor')")
        self.db.execute("INSERT INTO users(id,full_name,email,password_hash) VALUES('learner','Learner','l@test.invalid','hash')")
        self.db.execute("INSERT INTO users(id,full_name,email,password_hash) VALUES('other','Other','o@test.invalid','hash')")
        self.db.execute("INSERT INTO courses(id,instructor_id,title,slug,visibility) VALUES('course','teacher','SUPY Basics','supy-basics',?)", (visibility,))
        self.db.execute("INSERT INTO lessons(id,course_id,title,position) VALUES('lesson','course','First lesson',0)")
        if visibility == "published":
            self.db.execute("INSERT INTO enrollments(id,learner_id,course_id,status) VALUES('enrol','learner','course',?)", (enrollment_status,))

    def test_review_requires_enrollment(self):
        self.seed()
        self.db.execute("INSERT INTO course_reviews(id,course_id,learner_id,rating) VALUES('review','course','learner',5)")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO course_reviews(id,course_id,learner_id,rating) VALUES('invalid','course','other',4)")

    def test_review_rating_and_uniqueness(self):
        self.seed()
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO course_reviews(id,course_id,learner_id,rating) VALUES('bad','course','learner',9)")
        self.db.execute("INSERT INTO course_reviews(id,course_id,learner_id,rating) VALUES('good','course','learner',4)")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO course_reviews(id,course_id,learner_id,rating) VALUES('duplicate','course','learner',3)")

    def test_reset_token_hash_is_unique(self):
        self.seed()
        self.db.execute("INSERT INTO password_reset_tokens(id,user_id,token_hash,expires_at) VALUES('r1','learner','hash1','2030-01-01')")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO password_reset_tokens(id,user_id,token_hash,expires_at) VALUES('r2','learner','hash1','2030-01-01')")

    def test_audit_survives_actor_removal(self):
        self.seed()
        self.db.execute("INSERT INTO users(id,full_name,email,password_hash) VALUES('auditor','Auditor','a@test.invalid','hash')")
        self.db.execute("INSERT INTO audit_events(id,actor_user_id,action,resource_type) VALUES('event','auditor','user.test','user')")
        self.db.execute("DELETE FROM users WHERE id='auditor'")
        self.assertIsNone(self.db.execute("SELECT actor_user_id FROM audit_events WHERE id='event'").fetchone()[0])

    def test_draft_course_cannot_be_enrolled(self):
        self.seed(visibility="draft")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO enrollments(id,learner_id,course_id) VALUES('blocked','learner','course')")

    def test_progress_requires_active_enrollment(self):
        self.seed(enrollment_status="revoked")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO lesson_progress(learner_id,lesson_id,watched_seconds) VALUES('learner','lesson',30)")

    def test_progress_cannot_cross_learner(self):
        self.seed()
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO lesson_progress(learner_id,lesson_id,watched_seconds) VALUES('other','lesson',30)")

    def test_review_update_requires_enrollment(self):
        self.seed()
        self.db.execute("INSERT INTO course_reviews(id,course_id,learner_id,rating) VALUES('review','course','learner',4)")
        self.db.execute("UPDATE enrollments SET status='revoked' WHERE id='enrol'")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("UPDATE course_reviews SET rating=5 WHERE id='review'")


    def test_instructor_cannot_enroll_as_learner(self):
        self.seed()
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO enrollments(id,learner_id,course_id) VALUES('teacher-enrol','teacher','course')")

    def test_suspended_learner_cannot_enroll(self):
        self.seed()
        self.db.execute("UPDATE users SET status='suspended' WHERE id='other'")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO enrollments(id,learner_id,course_id) VALUES('suspended-enrol','other','course')")

    def test_progress_update_blocked_after_revocation(self):
        self.seed()
        self.db.execute("INSERT INTO lesson_progress(learner_id,lesson_id,watched_seconds) VALUES('learner','lesson',10)")
        self.db.execute("UPDATE enrollments SET status='revoked' WHERE id='enrol'")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("UPDATE lesson_progress SET watched_seconds=20 WHERE learner_id='learner' AND lesson_id='lesson'")

    def test_reactivation_blocked_for_draft_course(self):
        self.seed()
        self.db.execute("UPDATE courses SET visibility='draft' WHERE id='course'")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("UPDATE enrollments SET status='active' WHERE id='enrol'")
\nif __name__ == "__main__":
    unittest.main()
