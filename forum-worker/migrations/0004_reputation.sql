CREATE TABLE IF NOT EXISTS forum_votes (
 post_id TEXT NOT NULL REFERENCES forum_posts(id) ON DELETE CASCADE,
 voter_id TEXT NOT NULL REFERENCES forum_members(id) ON DELETE CASCADE,
 value INTEGER NOT NULL CHECK(value IN (-1,1)),
 reason TEXT NOT NULL CHECK(length(trim(reason)) BETWEEN 3 AND 1000),
 updated_at TEXT NOT NULL,
 PRIMARY KEY(post_id,voter_id)
);
CREATE INDEX IF NOT EXISTS forum_votes_voter ON forum_votes(voter_id);
