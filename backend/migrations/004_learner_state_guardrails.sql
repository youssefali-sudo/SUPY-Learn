PRAGMA foreign_keys = ON;

-- Re-check course visibility and learner eligibility on enrollment changes,
-- not only on initial enrollment creation.
CREATE TRIGGER IF NOT EXISTS trg_enrollment_guard_update
BEFORE UPDATE OF learner_id, course_id, status ON enrollments
FOR EACH ROW
WHEN NEW.status IN ('active','completed')
 AND (
   NOT EXISTS (
     SELECT 1 FROM courses
     WHERE id = NEW.course_id AND visibility = 'published'
   )
   OR NOT EXISTS (
     SELECT 1 FROM users
     WHERE id = NEW.learner_id AND role = 'learner' AND status = 'active'
   )
 )
BEGIN
  SELECT RAISE(ABORT, 'published course and active learner required');
END;

CREATE TRIGGER IF NOT EXISTS trg_enrollment_requires_active_learner
BEFORE INSERT ON enrollments
FOR EACH ROW
WHEN NOT EXISTS (
  SELECT 1 FROM users
  WHERE id = NEW.learner_id AND role = 'learner' AND status = 'active'
)
BEGIN
  SELECT RAISE(ABORT, 'active learner account required');
END;

-- Progress writes must continue to require access, including updates that only
-- change watched_seconds or completed_at.
CREATE TRIGGER IF NOT EXISTS trg_progress_requires_access_update
BEFORE UPDATE OF watched_seconds, completed_at ON lesson_progress
FOR EACH ROW
WHEN NOT EXISTS (
  SELECT 1
  FROM lessons l
  JOIN enrollments e ON e.course_id = l.course_id
  JOIN users u ON u.id = e.learner_id
  WHERE l.id = NEW.lesson_id
    AND e.learner_id = NEW.learner_id
    AND e.status = 'active'
    AND u.role = 'learner'
    AND u.status = 'active'
)
BEGIN
  SELECT RAISE(ABORT, 'active learner enrollment required for progress updates');
END;

CREATE INDEX IF NOT EXISTS idx_users_role_status ON users(role, status);
