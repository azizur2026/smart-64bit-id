-- Seed: two engines, both Class 0001. Safe to re-run.
INSERT INTO s64.virtual_engines(class_id,engine_no,physical_id,lifecycle_state,generation_epoch)
VALUES (1,42,'engine-a:9101','STATE_ACTIVE',1), (1,43,'engine-b:9102','STATE_ACTIVE',1)
ON CONFLICT (class_id,engine_no) DO NOTHING;

INSERT INTO s64.allocation_seq(class_id,engine_no) VALUES (1,42),(1,43)
ON CONFLICT (class_id,engine_no) DO NOTHING;

UPDATE s64.virtual_engines v SET local_watermark = a.next_local
FROM s64.allocation_seq a
WHERE a.class_id=v.class_id AND a.engine_no=v.engine_no;
