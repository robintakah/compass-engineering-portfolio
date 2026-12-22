BEGIN;
CREATE TABLE demo_asset (
  id text PRIMARY KEY CHECK (id ~ '^A-[0-9]{2,5}$'),
  name text NOT NULL CHECK (length(trim(name)) BETWEEN 1 AND 80),
  category text NOT NULL CHECK (category IN ('tool', 'book'))
);
CREATE INDEX demo_asset_category_idx ON demo_asset(category);
INSERT INTO demo_asset (id, name, category)
VALUES ('A-01', 'Fictional guide', 'book'), ('A-02', 'Fictional tool', 'tool');
COMMIT;
