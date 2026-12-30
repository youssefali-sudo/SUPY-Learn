PRAGMA foreign_keys = ON;

-- A learner may only enroll in a published course.
CREATE TRIGGER IF NOT EXISTS trg_enrollment_requires_published_course
BEFORE INSERT ON enrollments
FOR EACH ROW
WHEN NOT EXISTS (
  SELECT 1 FROM courses
  WHERE id = NEW.course_id AND visibility = 'published'
)
BEGIN
  SELECT RAISE(ABORT, 'course is not available for enrollment');
END;

-- Progress must belong to a lesson in a course the learner can access.
CREATE TRIGGER IF NOT EXISTS trg_progress_requires_enrollment_insert
BEFORE INSERT ON lesson_progress
FOR EACH ROW
WHEN NOT EXISTS (
  SELECT 1
  FROM lessons l
  JOIN enrollments e ON e.course_id = l.course_id
  WHERE l.id = NEW.lesson_id
    AND e.learner_id = NEW.learner_id
    AND e.status = 'active'
)
BEGIN
  SELECT RAISE(ABORT, 'active enrollment required for lesson progress');
END;

CREATE TRIGGER IF NOT EXISTS trg_progress_requires_enrollment_update
BEFORE UPDATE OF learner_id, lesson_id ON lesson_progress
FOR EACH ROW
WHEN NOT EXISTS (
  SELECT 1
  FROM lessons l
  JOIN enrollments e ON e.course_id = l.course_id
  WHERE l.id = NEW.lesson_id
    AND e.learner_id = NEW.learner_id
    AND e.status = 'active'
)
BEGIN
  SELECT RAISE(ABORT, 'active enrollment required for lesson progress');
END;

-- Review edits are also forbidden after enrollment access is revoked.
CREATE TRIGGER IF NOT EXISTS trg_review_requires_enrollment_update
BEFORE UPDATE OF course_id, learner_id, rating, body, status ON course_reviews
FOR EACH ROW
WHEN NOT EXISTS (
  SELECT 1 FROM enrollments
  WHERE learner_id = NEW.learner_id
    AND course_id = NEW.course_id
    AND status IN ('active','completed')
)
BEGIN
  SELECT RAISE(ABORT, 'review requires an active or completed enrollment');
END;

CREATE INDEX IF NOT EXISTS idx_progress_lesson ON lesson_progress(lesson_id);
CREATE INDEX IF NOT EXISTS idx_enrollments_course_status ON enrollments(course_id, status);
