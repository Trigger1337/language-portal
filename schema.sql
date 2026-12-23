PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS courses (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL
);
INSERT OR IGNORE INTO courses VALUES ('en','Английский язык'), ('fr','Французский язык'), ('de','Немецкий язык');
CREATE TABLE IF NOT EXISTS applications (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  full_name TEXT NOT NULL,
  phone TEXT NOT NULL,
  email TEXT NOT NULL,
  course_id TEXT NOT NULL REFERENCES courses(id),
  consent INTEGER NOT NULL CHECK(consent = 1),
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
