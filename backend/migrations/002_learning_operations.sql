PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS course_reviews (
 id TEXT PRIMARY KEY, course_id TEXT NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
 learner_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
 rating INTEGER NOT NULL CHECK(rating BETWEEN 1 AND 5),
 body TEXT NOT NULL DEFAULT '' CHECK(length(body) <= 2000),
 status TEXT NOT NULL DEFAULT 'published' CHECK(status IN ('published','hidden','pending')),
 created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
 updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
 UNIQUE(course_id, learner_id)
);
CREATE TABLE IF NOT EXISTS audit_events (
 id TEXT PRIMARY KEY, actor_user_id TEXT REFERENCES users(id) ON DELETE SET NULL,
 action TEXT NOT NULL CHECK(length(trim(action)) BETWEEN 2 AND 100),
 resource_type TEXT NOT NULL CHECK(length(trim(resource_type)) BETWEEN 2 AND 80),
 resource_id TEXT, details_json TEXT NOT NULL DEFAULT '{}',
 created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS password_reset_tokens (
 id TEXT PRIMARY KEY, user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
 token_hash TEXT NOT NULL UNIQUE, expires_at TEXT NOT NULL, consumed_at TEXT,
 created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS idx_reviews_course_status_created ON course_reviews(course_id,status,created_at DESC);
CREATE INDEX IF NOT EXISTS idx_audit_resource_created ON audit_events(resource_type,resource_id,created_at DESC);
CREATE INDEX IF NOT EXISTS idx_audit_actor_created ON audit_events(actor_user_id,created_at DESC);
CREATE INDEX IF NOT EXISTS idx_password_reset_user_expiry ON password_reset_tokens(user_id,expires_at);
CREATE TRIGGER IF NOT EXISTS trg_review_requires_enrollment BEFORE INSERT ON course_reviews
FOR EACH ROW WHEN NOT EXISTS (SELECT 1 FROM enrollments WHERE learner_id=NEW.learner_id AND course_id=NEW.course_id AND status IN ('active','completed'))
BEGIN SELECT RAISE(ABORT,'review requires an active or completed enrollment'); END;
CREATE TRIGGER IF NOT EXISTS trg_review_updated_at AFTER UPDATE OF rating,body,status ON course_reviews
FOR EACH ROW BEGIN UPDATE course_reviews SET updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now') WHERE id=NEW.id; END;
